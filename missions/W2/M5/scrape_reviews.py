import requests
from bs4 import BeautifulSoup
import time
import random
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException

def scrape_rotten_tomatoes_reviews_selenium(url):
    all_reviews_data = []
    print(f"Scraping reviews from {url} using Selenium...")

    service = Service('/Users/admin/data_engineering_course_materials/chromedriver')

    options = webdriver.ChromeOptions()
    options.add_argument('--headless') # 백그라운드에서 실행
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')

    driver = None
    try:
        driver = webdriver.Chrome(service=service, options=options)
        driver.get(url)

        # 페이지 로드를 기다림
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'div.review-row[data-qa="review-item"]'))
        )
        print("Initial page loaded.")

        # "Load More" 버튼을 반복적으로 클릭하여 모든 리뷰 로드
        while True:
            try:
                load_more_button = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, 'rt-button[data-qa="load-more-btn"]'))
                )
                # 버튼이 보이지 않으면 스크롤
                driver.execute_script("arguments[0].scrollIntoView(true);", load_more_button)
                time.sleep(0.5) # 스크롤 후 잠시 대기
                load_more_button.click()
                print("Clicked 'Load More' button.")
                time.sleep(random.uniform(2, 4)) # 새 리뷰 로드를 위해 충분히 대기
            except (NoSuchElementException, TimeoutException):
                print("No more 'Load More' button found or button not clickable.")
                break # 더 이상 버튼이 없으면 루프 종료
            except Exception as e:
                print(f"An error occurred while clicking 'Load More': {e}")
                break # 다른 오류 발생 시 루프 종료

        print("All reviews loaded (or 'Load More' button exhausted). Parsing page source.")
        
        # 모든 리뷰가 로드된 후 페이지 소스 가져오기
        soup = BeautifulSoup(driver.page_source, 'html.parser')

        # 각 리뷰 블록 추출
        review_blocks = soup.find_all('div', class_='review-row', attrs={'data-qa': 'review-item'})
        
        if not review_blocks:
            print("Error: No review blocks found after loading all content.")
            return []

        for block in review_blocks:
            review_text = None
            sentiment_label = None

            # 리뷰 텍스트 추출
            text_element = block.find('p', class_='review-text', attrs={'data-qa': 'review-quote'})
            if text_element:
                review_text = text_element.get_text(strip=True)

            # 감성 라벨 추출
            score_icon_critics = block.find('score-icon-critics')
            if score_icon_critics and 'sentiment' in score_icon_critics.attrs:
                sentiment_value = score_icon_critics['sentiment']
                if sentiment_value == 'POSITIVE':
                    sentiment_label = 'Positive'
                elif sentiment_value == 'NEGATIVE':
                    sentiment_label = 'Negative'

            if review_text and sentiment_label:
                all_reviews_data.append({
                    'text': review_text,
                    'sentiment': sentiment_label
                })
            # else: # 디버깅을 위해 주석 처리
            #     if not review_text:
            #         print(f"Warning: Review text not found in block: {block.prettify()[:200]}...")
            #     if not sentiment_label:
            #         print(f"Warning: Sentiment label not found in block: {block.prettify()[:200]}...")

    except Exception as e:
        print(f"An unexpected error occurred during Selenium scraping: {e}")
    finally:
        if driver:
            driver.quit()

    return all_reviews_data

if __name__ == "__main__":
    target_url = "https://www.rottentomatoes.com/m/jurassic_world_rebirth/reviews"
    reviews_data = scrape_rotten_tomatoes_reviews_selenium(target_url)

    if reviews_data:
        print(f"\nSuccessfully scraped {len(reviews_data)} reviews.")
        with open("critic_reviews_labeled.json", "w", encoding="utf-8") as f:
            json.dump(reviews_data, f, ensure_ascii=False, indent=4)
        print("Labeled reviews saved to critic_reviews_labeled.json")
    else:
        print("No reviews scraped or an error occurred.")
