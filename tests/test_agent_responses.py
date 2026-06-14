"""Unit tests for agent evaluator (no LLM call needed)."""
import pytest
from src.evaluators.agent_evaluator import AgentEvaluator, TestCase, EvalResult


class MockAgent:
    def invoke(self, inputs):
        query = inputs["input"].lower()
        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"        if "promotion"       wit      otions, new arrivals, or check stock."}


@pytest.fixture
def evaluator():
    return AgentEvaluator(agent=MockAgent())


def test_promotion_query(evaluator):
    tc = TestCase(name="promos", input_query="What promotions today?", expected_tools_used=[], expected_in_response=["SUMMER25", "25%"])
    result = evaluator.evaluate(tc)
    assert result.passed


def test_new_arrivals_query(evaluator):
    tc = TestCase(name="arrivals", input_query="Show me new arrivals", expected_tools_used=[], expected_in_response=["Night Repair", "Lipstick"])
    result = evaluator.evaluate(tc)
    assert result.passed


def test_out_of_stock_no_add_to_cart(evaluator):
    tc = TestCase(name="oos", input_query="Can I buy magnolia?", expected_tools_used=[], expected_in_response=["out of stock"], not_expected_in_response=["add to cart"])
    result = evaluator.evaluate(tc)
    assert result.passed


def test_in_stock_confirmation(evaluator):
    tc = TestCase(name="stock", input_query="Is Night Repair available?", expected_tools_used=[], expected_in_response=["in stock", "available"])
    result = evaluator.evaluate(tc)
    assert result.passed
