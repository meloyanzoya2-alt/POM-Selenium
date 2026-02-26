# from time import sleep
#
# from pages.base_page import BasePage
# from selenium.webdriver.common.by import By
#
#
# class Orange(BasePage):
#     url = 'https://opensource-demo.orangehrmlive.com/web/index.php/auth/login'
#     username = (By.NAME, 'username')
#     password = (By.NAME, 'password')
#     login_button = (By.CLASS_NAME, 'orangehrm-login-button')
#     success_message_locator= (By.CLASS_NAME, 'oxd-topbar-header-title')
#     success_message = "Dashboard"
#     admin_button = (By.XPATH, "//span[text()='Admin']")
#     add_button = (By.XPATH, "//button[normalize-space()='Add']")
#     user_role_dropdown = (By.XPATH,"//label[text()='User Role']/ancestor::div[contains(@class,'oxd-input-group')]//div[contains(@class,'oxd-select-text')]")
#     admin_role_option = (By.XPATH, "//div[@role='option']//span[text()='Admin']")
#     status_dropdown = (By.XPATH,"//label[text()='Status']/ancestor::div[contains(@class,'oxd-input-group')]//div[contains(@class,'oxd-select-text')]")
#     enabled_option = (By.XPATH, "//div[@role='option']//span[text()='Enabled']")
#     employee_name_input = (By.XPATH,"//label[text()='Employee Name']/following::input[1]")
#     new_username_input = (By.XPATH,"//label[text()='Username']/following::input[1]")
#     password_input = (By.XPATH, "//label[text()='Password']/following::input[1]")
#     confirm_password_input = (By.XPATH, "//label[text()='Confirm Password']/following::input[1]")
#     save_button = (By.XPATH, "//button[normalize-space()='Save']")
#     added_success_message = (By.XPATH, "//div[contains(@class,'oxd-toast-content')]//p")
#
#     def open_url(self):
#         self.load(self.url)
#
#     def type_username(self, username):
#         self.bot.type(self.username, username)
#
#     def type_password(self, password):
#         self.bot.type(self.password, password)
#
#     def login_click(self):
#         self.bot.click(self.login_button)
#
#     def is_login_successful(self):
#         return self.success_message == self.bot.element_text(self.success_message_locator)
#
#     def admin_click(self):
#         self.bot.click(self.admin_button)
#
#     def add_button_click(self):
#         self.bot.click(self.add_button)
#
#     def select_user_role_admin(self):
#         self.bot.click(self.user_role_dropdown)
#         self.bot.click(self.admin_role_option)
#
#     def select_status(self, status):
#         self.bot.click(self.status_dropdown)
#         option = (By.XPATH, f"//div[@role='option']//span[text()='{status}']")
#         self.bot.click(option)
#
#     def type_employee_name(self, name):
#         self.bot.type(self.employee_name_input, name)
#
#     def type_new_username(self, username):
#         self.bot.type(self.new_username_input, username)
#
#     def type_password_2(self, password):
#         self.bot.type(self.password_input, password)
#
#     def type_confirm_password(self, password):
#         self.bot.type(self.confirm_password_input, password)
#
#     def click_save(self):
#         self.bot.click(self.save_button)
#
#     def get_success_message_text(self):
#         return self.bot.element_text(self.added_success_message)
#
#     def login(self, username, password,status):
#         self.open_url()
#         self.type_username(username)
#         self.type_password(password)
#         self.login_click()
#         self.admin_click()
#         self.add_button_click()
#         self.select_user_role_admin()
#         self.select_status(status)
#
#     def add_new_user(self, employee_name, new_username, password):
#             self.type_employee_name(employee_name)
#             self.type_new_username(new_username)
#             self.type_password_2(password)
#             self.type_confirm_password(password)
#             self.click_save()
#             return self.get_success_message_text()