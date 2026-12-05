"""
alwaysdata_login.py - 无头浏览器登录 alwaysdata 管理后台

使用 selenium + Chrome headless 模式
兼容本地运行和 GitHub Actions 环境
"""

import os
import time
import sys
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


def setup_headless_browser():
    """配置 Chrome 无头浏览器"""
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-software-rasterizer")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument(
        "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )

    # GitHub Actions / Linux 环境需要指定 chrome 路径
    chrome_path = os.environ.get("CHROME_PATH", None)
    if chrome_path:
        chrome_options.binary_location = chrome_path

    # 自动寻找 ChromeDriver
    service = Service()
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver


def login_alwaysdata(driver, email, password):
    """
    登录 alwaysdata 管理后台

    Args:
        driver: selenium webdriver 实例
        email: 邮箱/用户名
        password: 密码

    Returns:
        dict: {"success": bool, "url": str, "title": str, "message": str}
    """
    url = "https://admin.alwaysdata.com/login/"
    print(f"[*] 正在访问登录页面: {url}")
    driver.get(url)

    wait = WebDriverWait(driver, 30)

    try:
        # 等待用户名输入框
        print("[*] 等待用户名输入框...")
        username_input = wait.until(
            EC.presence_of_element_located((By.ID, "id_login"))
        )
        username_input.clear()
        username_input.send_keys(email)
        print(f"[+] 已输入用户名")

        # 等待密码输入框
        print("[*] 等待密码输入框...")
        password_input = wait.until(
            EC.presence_of_element_located((By.ID, "id_password"))
        )
        password_input.clear()
        password_input.send_keys(password)
        print("[+] 已输入密码")

        # 点击登录按钮
        print("[*] 寻找登录按钮...")
        login_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@type, 'submit')]"))
        )
        login_button.click()
        print("[+] 已点击登录按钮")

        # 等待页面变化
        time.sleep(5)

        current_url = driver.current_url
        page_title = driver.title

        print(f"[+] 当前URL: {current_url}")
        print(f"[+] 页面标题: {page_title}")

        # 检查是否登录成功
        if "login" not in current_url.lower():
            print("[OK] 登录成功！")
            return {
                "success": True,
                "url": current_url,
                "title": page_title,
                "message": "登录成功",
            }
        else:
            print("[FAIL] 登录失败，请检查用户名和密码")
            return {
                "success": False,
                "url": current_url,
                "title": page_title,
                "message": "登录失败，请检查用户名和密码",
            }

    except Exception as e:
        print(f"[FAIL] 登录过程中出错: {e}")
        error_msg = str(e)
        return {
            "success": False,
            "url": "",
            "title": "",
            "message": f"错误: {error_msg}",
        }
        raise


def main(email=None, password=None):
    """
    主函数

    Args:
        email: 邮箱，如果为 None 则从环境变量 ALWAYSDATA_EMAIL 读取
        password: 密码，如果为 None 则从环境变量 ALWAYSDATA_PASSWORD 读取
    """
    if email is None:
        email = os.environ.get("ALWAYSDATA_EMAIL", "")
    if password is None:
        password = os.environ.get("ALWAYSDATA_PASSWORD", "")

    if not email or not password:
        print("[ERROR] 请设置 ALWAYSDATA_EMAIL 和 ALWAYSDATA_PASSWORD 环境变量")
        sys.exit(1)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    driver = None

    try:
        print(f"[*] 登录时间: {timestamp}")
        print("=" * 50)

        driver = setup_headless_browser()
        print("[OK] 浏览器启动成功")

        result = login_alwaysdata(driver, email, password)

        print("=" * 50)
        print(f"  结果: {result['message']}")
        print(f"  时间: {timestamp}")
        print("=" * 50)

        return result

    except Exception as e:
        print(f"[-] 程序异常: {e}")
        return {
            "success": False,
            "url": "",
            "title": "",
            "message": f"程序异常: {str(e)}",
        }

    finally:
        if driver:
            driver.quit()
            print("[+] 浏览器已关闭")


if __name__ == "__main__":
    result = main()
    sys.exit(0 if result["success"] else 1)
