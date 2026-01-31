def evaluate_submission(user_output: str, test_cases: list) -> dict:
    expected_outputs = [case["output"] for case in test_cases]

    if user_output in expected_outputs:
        return {
            "status": "correct",
            "passed": len(test_cases),
            "total": len(test_cases)
        }

    return {
        "status": "incorrect",
        "passed": 0,
        "total": len(test_cases)
    }
