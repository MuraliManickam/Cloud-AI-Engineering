from app.config import settings


def test_configuration():

    print("Application:", settings.app_name)
    print("Environment:", settings.app_env)
    print("Debug mode:", settings.debug_mode)
    print("Log level:", settings.log_level)

    assert settings.app_name == "Incident Management API"
    assert settings.app_env == "development"
    assert settings.debug_mode is True
    assert settings.log_level == "DEBUG"


if __name__ == "__main__":
    test_configuration()