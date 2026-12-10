import os
from pathlib import Path
import unittest

from playwright.sync_api import expect, sync_playwright


PAGE = Path(__file__).resolve().parents[1].joinpath("index.html").as_uri()


class FlashcardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        playwright = sync_playwright().start()
        cls.addClassCleanup(playwright.stop)
        cls.browser = playwright.chromium.launch(channel=os.getenv("TEST_BROWSER_CHANNEL"))
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        context = self.browser.new_context()
        self.addCleanup(context.close)
        self.page = context.new_page()
        self.page.goto(PAGE)
        self.loc = self.page.locator

    def test_flip_and_persist_review_card(self):
        self.loc("#card").click()
        expect(self.loc("#word")).to_have_text("hành trình")
        self.loc("#save").click()
        self.page.reload()
        self.loc("#topic").select_option("Ôn lại")
        expect(self.loc("#word")).to_have_text("journey")
        self.loc("#save").click()
        expect(self.loc("#word")).to_have_text("Chưa có thẻ")

    def test_custom_card_search_typing_and_history(self):
        self.loc("#library > summary").click()
        self.page.get_by_text("Tạo hoặc sửa thẻ cá nhân", exact=True).click()
        self.loc("#customWord").fill("meadow")
        self.loc("#customMeaning").fill("đồng cỏ")
        self.loc("#customExample").fill("We crossed the meadow.")
        self.page.get_by_role("button", name="Lưu thẻ", exact=True).click()
        self.page.reload()
        self.loc("#library > summary").click()
        self.loc("#searchWord").fill("dong co")
        self.page.get_by_role("button", name="Mở thẻ", exact=True).click()
        expect(self.loc("#topic")).to_have_value("Thẻ của tôi")
        self.loc("#startTyping").click()
        self.loc("#entry").fill("   ")
        self.loc("#entry").press("Enter")
        expect(self.loc("#feedback")).to_have_text("Hãy nhập một từ tiếng Anh.")
        self.loc("#entry").fill("  MEADOW  ")
        self.loc("#entry").press("Enter")
        self.loc("#advance").click()
        expect(self.loc("#question")).to_have_text("1 / 1 câu đúng")
        self.page.reload()
        self.loc("#stats summary").click()
        expect(self.loc("#history li")).to_contain_text("Thẻ của tôi · Luyện gõ từ · 1/1")

    def test_quiz_marks_known_answer(self):
        self.loc("#save").click()
        self.loc("#topic").select_option("Ôn lại")
        self.loc("#startQuiz").click()
        expect(self.loc("#answers button")).to_have_count(4)
        self.page.get_by_role("button", name="hành trình", exact=True).click()
        self.loc("#advance").click()
        expect(self.loc("#question")).to_have_text("1 / 1 câu đúng")

    def test_offline_tutor_lookup(self):
        self.loc("#tutor summary").click()
        self.loc("#message").fill("journey nghĩa là gì?")
        self.loc("#sendChat").click()
        expect(self.loc("#conversation")).to_contain_text("journey — hành trình")
