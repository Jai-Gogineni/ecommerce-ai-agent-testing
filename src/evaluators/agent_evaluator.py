"""Agent Evaluator — Tests AI shopping assistant for correctness, relevance, and self-healing."""
from dataclasses import dataclass
from typing import Callable
from langchain.agents import AgentExecutor


@dataclass
class TestCase:
    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A single test case for the AI agent."""    """A silf,    """A single test) -> EvalResult:
        """Run a single test case against the agent."""
        result = self.agent.invoke({"input": test_case.input_query})
        response = result.get("output", "")
        
        # Check expected content in response
        for expected in test_case.expected_in_response:
            if expected.lower() not in response.lower():
                return EvalResult(
                    test_name=test_case.name,
                    passed=False,
                    response=response,
                    tools_called=[],
                    failure_reason=f"Expected '{expected}' not found in response"
                )

        # Check unwanted content not in response
        for not_expected in test_case.not_expected_in_response:
            if not_expected.lower() in response.lower():
                return EvalResult(
                    test_name=test_case.name,
                    passed=False,
                    response=response,
                    tools_called=[],
                    failure_reason=f"Unexpected '{not_expected}' found in response"
                )

        return EvalResult(test_name=test_case.name, passed=True, response=response, tools_called=[])

    def run_suite(self, test_cases: list[TestCase]) -> list[EvalResult]:
        """Run all test cases and return results."""
        return [self.evaluate(tc) for tc in test_cases]
