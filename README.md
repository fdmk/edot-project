# Run specific test case
pytest -v tests/WEB001_Login.py

# Run all test cases (test suite)
pytest -v

# Run specific test case with allure report
pytest -v tests/WEB001_Login.py --alluredir=allure-results

# Generate Allure Report
allure generate allure-results -o allure-report --clean

# Open Allure Report
allure open allure-report
