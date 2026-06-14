"""Pre-defined test scenarios for the shopping assistant agent."""
from src.evaluators.agent_evaluator import TestCase

PROMOTION_TESTS = [
    TestCase(
        name="ask_about_promotions",
        input_query="What promotions do you have today?",
        expected_tools_used=["get_todays_promotions"],
        expected_in_response=["SUMMER25", "25%"],
    ),
    TestCase(
        name="ask_skincare_promotions",
        input_query="Any deals on skincare right now?",
        expected_tools_used=["get_todays_promotions"],
        expected_in_response=["skincare", "SUMM        expected_in_response=["skincare", "SUMM        expected_in_response=["skincare", "SUMM        expected_in_response=["skincare", "SUMM        expected_in_response=["skincare", "SUMM        expected_in_response=["skincare", "SUMM        expected_in_response=["skincare", "SUMM        expected_in_response=["skincare", "SUMM        expected_in_response=["skincare", s_u        expectarrivals"],
        expected_in_response=["makeup"],
    ),
]

STOCK_AND_SELF_HEAL_TESTS = [
    TestCase(
        name="check_in_stock_product",
        input_query="Is the Advanced Night Repair Serum available?",
        expected_tools_used=["check_stock"],
        expected_in_response=["in stock", "available"],
    ),
    TestCase(
        name="check_out_of_stock_suggests_alternative",
        input_query="Can I buy the Beautiful Magnolia perfume?",
        expected_tools_used=["check_stock"],
        expected_in_response=["out of stock"],
        not_expected_in_response=["add to cart"],
    ),
]

ALL_TESTS = PROMOTION_TESTS + NEW_ARRIVALS_TESTS + STOCK_AND_SELF_HEAL_TESTS
