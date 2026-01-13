# coding=utf-8
"""
Author:瑞琪
Time:2026/1/10 16:04
"""
from appium.options.android import UiAutomator2Options
from appium import webdriver
import subprocess
import time

# 1. 先monkey启动应用
adb_path = "/Users/zhouruiqi/platform-tools/adb"
print("正在启动应用...")

result = subprocess.run(
    [adb_path, "shell", "monkey", "-p", "com.baidu.yuedu", "1"],
    capture_output=True,
    text=True
)

print(f"启动结果: {result.stdout.strip() if result.returncode == 0 else '可能已启动'}")

# 2. 等待应用启动
time.sleep(3)

# 3. 连接应用并指定SplashActivity
options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "95ec77e"
options.app_package = "com.baidu.yuedu"
options.app_activity = "com.baidu.yuedu.splash.SplashActivity"  # 指定SplashActivity
options.noReset = True

try:
    driver = webdriver.Remote(
        command_executor='http://127.0.0.1:4723/wd/hub',
        options=options
    )

    size = driver.get_window_size()
    print(size)
    print("✅ 成功！")
    print(f"当前Activity: {driver.current_activity}")



    # 测试稳定性
    time.sleep(10)
    print("应用运行正常！")

 # 在这里添加你的测试代码

except Exception as e:
    print(f"失败: {e}")
    print("\n如果失败，请尝试：")
    print("1. 手动在手机上打开百度阅读")
    print("2. 运行方案2（只连接，不启动）")

finally:
    if 'driver' in locals():
        driver.quit()
        print("会话已关闭")







