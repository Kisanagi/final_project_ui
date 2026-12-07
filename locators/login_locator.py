class LoginLocator:
    EMAIL_INPUT = "[data-qa='login-email']"
    PASSWORD_INPUT = "[data-qa='login-password']"
    LOGIN_BUTTON = "[data-qa='login-button']"
    LOGIN_HEADING = "Login to your account"
    ERROR_MESSAGE = "form[action='/login'] p"
    LOGGED_IN_NAME = "#header li:has-text('Logged in as') b"
    LOGOUT_LINK = "a[href='/logout']"
