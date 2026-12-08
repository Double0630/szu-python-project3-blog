"""Capture browser screenshots for the experiment report."""

from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_URL = "http://127.0.0.1:8000"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = Path(r"E:\大二上\python\project_3\Blog_Experiment_Report\figs")
OUT.mkdir(parents=True, exist_ok=True)


def capture() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=EDGE, headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)

        page.goto(BASE_URL, wait_until="networkidle")
        page.screenshot(path=OUT / "home.png")

        page.goto(f"{BASE_URL}/accounts/login/", wait_until="networkidle")
        page.screenshot(path=OUT / "login.png")
        page.get_by_label("用户名").fill("admin")
        page.get_by_label("密码").fill("Admin12345!")
        page.get_by_role("button", name="登录").click()
        page.wait_for_load_state("networkidle")

        page.goto(f"{BASE_URL}/post/new/", wait_until="networkidle")
        page.get_by_label("标题").fill("用 Django 搭建我的第一个博客")
        page.get_by_label("正文").fill(
            "今天完成了博客系统的第一个可运行版本。\n\n"
            "通过 ModelForm 创建文章表单，在视图中绑定 request.user，"
            "再使用模板渲染文章列表。发布成功后会跳转到文章详情页。\n\n"
            "下一步计划补全编辑功能和作者权限校验。"
        )
        page.screenshot(path=OUT / "editor.png")
        page.get_by_role("button", name="保存文章").click()
        page.wait_for_load_state("networkidle")
        page.screenshot(path=OUT / "post_detail.png")

        page.get_by_role("link", name="编辑这篇文章").click()
        page.wait_for_load_state("networkidle")
        page.get_by_label("正文").fill(
            "今天完成了博客系统的第一个可运行版本。\n\n"
            "通过 ModelForm 创建文章表单，在视图中绑定 request.user，"
            "再使用模板渲染文章列表。发布成功后会跳转到文章详情页。\n\n"
            "下一步计划补全编辑功能和作者权限校验。\n\n"
            "补充：编辑功能已完成，非作者访问编辑地址会返回 404。"
        )
        page.get_by_role("button", name="保存文章").click()
        page.wait_for_load_state("networkidle")
        page.screenshot(path=OUT / "post_detail_edited.png")

        browser.close()


if __name__ == "__main__":
    capture()