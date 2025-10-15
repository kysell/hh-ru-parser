import argparse
import sys
import os
import time
import pandas as pd
from datetime import datetime
from urllib.parse import quote
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
from selenium_stealth import stealth

# Добавь этот оптимизированный код вместо текущего

class HHSeleniumParser:
    def __init__(self, headless=False):
        self.driver = None
        self.vacancies = []
        self.headless = headless
        self.setup_driver()
    
    def setup_driver(self):
        """Максимально быстрая настройка Chrome"""
        chrome_options = Options()
        
        if self.headless:
            chrome_options.add_argument("--headless=new")
        
        # Критические опции для скорости
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Максимальное ускорение загрузки
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")  # ✅ УСКОРЕНИЕ: без картинок
        chrome_options.add_argument("--disable-javascript")  # ✅ УСКОРЕНИЕ: без JS (осторожно!)
        
        # Оптимизация сети
        chrome_options.add_argument("--disable-background-timer-throttling")
        chrome_options.add_argument("--disable-backgrounding-occluded-windows")
        chrome_options.add_argument("--disable-renderer-backgrounding")
        
        # User agent и окно
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        chrome_options.add_argument("--window-size=1920,1080")
        
        try:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            stealth(self.driver,
                languages=["ru-RU", "ru"],
                vendor="Google Inc.",
                platform="Win32",
                fix_hairline=True,
            )
            
        except Exception as e:
            print(f"❌ Ошибка запуска: {e}")
            raise
    
    def wait_for_vacancies_fast(self, timeout=8):  # ⚡ Уменьшили таймаут
        """Сверхбыстрое ожидание"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "[data-qa=vacancy-serp__vacancy]"))
            )
            return True
        except TimeoutException:
            # Быстрая проверка альтернативных селекторов
            try:
                self.driver.find_element(By.CSS_SELECTOR, ".vacancy-serp-item")
                return True
            except:
                return False

    def search_via_direct_url(self, search_query="Python"):
        """Максимально быстрый поиск"""
        try:
            search_url = f"https://hh.ru/search/vacancy?text={quote(search_query)}&search_field=name&items_on_page=20"
            print(f"🔗 {search_url}")
            
            self.driver.get(search_url)
            time.sleep(1.5)  # ⚡ Уменьшили задержку
            
            return self.wait_for_vacancies_fast(6)  # ⚡ Быстрее ожидание
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            return False

    def extract_vacancy_data_fast(self, card):
        """Ультрабыстрый парсинг карточки"""
        try:
            # Единый поиск всех элементов за один проход
            title_elem = card.find_element(By.CSS_SELECTOR, "[data-qa=serp-item__title]")
            title = title_elem.text.strip()
            link = title_elem.get_attribute("href").split("?")[0]
            
            # Быстрый поиск в тексте карточки
            card_text = card.text
            lines = card_text.split('\n')
            
            # Супербыстрый поиск данных
            experience, company, salary = "Не указан", "Не указано", "Не указана"
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                    
                if 'Опыт' in line and experience == "Не указан":
                    experience = line
                elif any(indicator in line.lower() for indicator in ['руб', '₽', '$', '€']) and salary == "Не указана":
                    if self._is_salary_fast(line):
                        salary = self._clean_salary_fast(line)
                elif len(line) > 2 and len(line) < 50 and company == "Не указано":
                    # Эвристика для компании
                    if not any(word in line.lower() for word in ['опыт', 'python', 'разработчик', 'смотрят']):
                        company = line
            
            return {
                "title": title,
                "company": company,
                "experience": experience,
                "salary": salary,
                "link": link,
                "parsed_at": datetime.now().isoformat()
            }
            
        except Exception:
            return None

    def _is_salary_fast(self, text):
        """Сверхбыстрая проверка зарплаты"""
        return (text and 
                any(char.isdigit() for char in text) and
                any(indicator in text.lower() for indicator in ['руб', '₽', '$', '€', 'з/п']))

    def _clean_salary_fast(self, salary_text):
        """Мгновенная очистка зарплаты"""
        return salary_text.replace('₽', 'руб.').replace('..', '.').strip()

    def parse_page_ultra_fast(self):
        """Максимально быстрый парсинг страницы"""
        try:
            # Быстрый поиск всех карточек
            cards = self.driver.find_elements(By.CSS_SELECTOR, "[data-qa=vacancy-serp__vacancy], .vacancy-serp-item")
            if not cards:
                return []
            
            # Параллельный парсинг
            vacancies = []
            for card in cards:
                data = self.extract_vacancy_data_fast(card)
                if data:
                    vacancies.append(data)
            
            return vacancies
            
        except Exception:
            return []

    def can_go_next_fast(self):
        """Мгновенная проверка следующей страницы"""
        try:
            next_btn = self.driver.find_element(By.CSS_SELECTOR, "[data-qa=pager-next]")
            return "bloko-button_disabled" not in next_btn.get_attribute("class")
        except:
            return False

    def go_next_page_fast(self):
        """Сверхбыстрый переход"""
        try:
            if not self.can_go_next_fast():
                return False
            
            next_btn = self.driver.find_element(By.CSS_SELECTOR, "[data-qa=pager-next]")
            current_url = self.driver.current_url
            
            # Клик без ожидания
            self.driver.execute_script("arguments[0].click()", next_btn)
            
            # Минимальное ожидание
            WebDriverWait(self.driver, 5).until(  # ⚡ Уменьшили ожидание
                lambda d: d.current_url != current_url
            )
            
            time.sleep(0.5)  # ⚡ Минимальная пауза
            return True
            
        except Exception:
            return False

    def parse_all_pages_ultra_fast(self, max_pages=100):  # ✅ Увеличили до 100 страниц
        """Ультрабыстрый парсинг всех страниц"""
        page_num = 1
        empty_count = 0
        
        print(f"\n⚡ Парсинг до {max_pages} страниц...")
        start_time = time.time()
        
        while page_num <= max_pages and empty_count < 2:
            # Быстрый парсинг текущей страницы
            vacancies = self.parse_page_ultra_fast()
            
            if not vacancies:
                empty_count += 1
                if empty_count >= 2:
                    break
                continue
            
            empty_count = 0
            self.vacancies.extend(vacancies)
            
            # Быстрый вывод прогресса
            elapsed = time.time() - start_time
            speed = len(self.vacancies) / elapsed if elapsed > 0 else 0
            print(f"📄 {page_num}: {len(vacancies)} вакансий | Всего: {len(self.vacancies)} | Скорость: {speed:.1f} вак/сек")
            
            # Быстрый переход
            if page_num < max_pages and self.can_go_next_fast():
                if self.go_next_page_fast():
                    page_num += 1
                else:
                    break
            else:
                break
        
        total_time = time.time() - start_time
        print(f"\n⏱️  Общее время: {total_time:.1f} сек")
        print(f"🚀 Средняя скорость: {len(self.vacancies)/total_time:.1f} вак/сек")
        
        return page_num

    def remove_duplicates_fast(self):
        """Быстрое удаление дубликатов"""
        seen = set()
        unique = []
        
        for vac in self.vacancies:
            key = (vac['title'].lower(), vac['company'].lower())
            if key not in seen:
                seen.add(key)
                unique.append(vac)
        
        removed = len(self.vacancies) - len(unique)
        if removed > 0:
            print(f"🗑️ Удалено дубликатов: {removed}")
        
        self.vacancies = unique
        return removed

    def save_data_fast(self, filename="data/vacancies.csv"):
        """Быстрое сохранение"""
        if not self.vacancies:
            return False
        
        os.makedirs("data", exist_ok=True)
        
        try:
            pd.DataFrame(self.vacancies).to_csv(filename, index=False, encoding='utf-8-sig')
            print(f"💾 Сохранено: {filename}")
            return True
        except Exception as e:
            print(f"❌ Ошибка сохранения: {e}")
            return False

    def show_stats_fast(self):
        """Быстрая статистика"""
        if not self.vacancies:
            return
        
        total = len(self.vacancies)
        with_salary = sum(1 for v in self.vacancies if v['salary'] != 'Не указана')
        
        print(f"\n📊 Статистика:")
        print(f"   Всего вакансий: {total}")
        print(f"   С зарплатой: {with_salary} ({with_salary/total*100:.1f}%)")
        print(f"   Без зарплаты: {total-with_salary} ({(total-with_salary)/total*100:.1f}%)")

    def run_ultra_fast(self, search_query="Python разработчик", max_pages=None):
        """Запуск ультрабыстрого парсера"""
        print("🚀 ЗАПУСК УЛЬТРАБЫСТРОГО ПАРСЕРА HH.ru")
        print("=" * 50)
        
        try:
            if not self.search_via_direct_url(search_query):
                return
            
            total_pages = self.parse_all_pages_ultra_fast(max_pages or 100)  # ✅ Лимит 100 страниц
            
            print(f"\n" + "=" * 50)
            print(f"🎉 ЗАВЕРШЕНО!")
            print(f"📄 Обработано страниц: {total_pages}")
            
            if self.vacancies:
                self.remove_duplicates_fast()
                print(f"📊 Уникальных вакансий: {len(self.vacancies)}")
                
                if self.save_data_fast():
                    self.show_stats_fast()
            else:
                print("😔 Вакансии не найдены")
                    
        except Exception as e:
            print(f"💥 Ошибка: {e}")
        finally:
            self.close()

    def close(self):
        """Закрытие браузера"""
        if self.driver:
            self.driver.quit()
            print("🔚 Завершено")


def main():
    parser = argparse.ArgumentParser(description='Ультрабыстрый парсер вакансий с HH.ru')
    parser.add_argument('profession', nargs='?', default='Python разработчик',
                       help='Название профессии для поиска (по умолчанию: Python разработчик)')
    parser.add_argument('--pages', type=int, default=None,
                       help='Количество страниц для парсинга (по умолчанию: 100)')
    parser.add_argument('--headless', action='store_true',
                       help='Запуск в фоновом режиме')
    
    args = parser.parse_args()
    
    print(f"🔍 Поиск вакансий: {args.profession}")
    print(f"📄 Страниц: {args.pages if args.pages else '100 (максимум)'}")
    print(f"👻 Режим: {'фоновый' if args.headless else 'видимый'}")
    print("=" * 50)
    
    try:
        parser = HHSeleniumParser(headless=args.headless)
        parser.run_ultra_fast(
            search_query=args.profession,
            max_pages=args.pages
        )
    except Exception as e:
        print(f"💥 Ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()