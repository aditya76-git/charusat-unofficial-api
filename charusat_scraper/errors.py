class MissingCredentialsError(Exception):
    '''
    Exception raised for missing credentials.
    '''
    pass


class CaptchaRequiredError(Exception):
    '''
    Exception raised when CHARUSAT e-Governance requires human CAPTCHA verification.
    '''
    def __init__(self, message="CAPTCHA verification required. Call fetch_captcha_image() and login_with_captcha(code).", captcha_bytes=None):
        super().__init__(message)
        self.captcha_bytes = captcha_bytes


class SessionExpiredError(Exception):
    '''
    Exception raised when the authenticated portal session has expired.
    '''
    pass
