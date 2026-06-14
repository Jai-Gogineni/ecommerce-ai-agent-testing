# E-Commerce AI Agent Testing Framework

[![CI](https://github.com/Jai-Gogineni/ecommerce-ai-agent-testing/actions/workflows/ci.yml/badge.svg)](https://github.com/Jai-Gog[![CI](https://github.com/Jai-Gogineni/ecommerce-ai-agent-testing/actions/workflows/ci.yml/badge.svg)](https://github.SE)[![CI](https:tt[![CI](https://github.com/Jai-Gogineni/ecommerce-ai-agent-testing/actions/workflows/ci.yml/badge.svg)](https://github.com/Jai-Gog[![CI](https://github.com/Ja.la[![ha[![CI](https://github.com/Jai-Gogineni/ecommerce-ai-agent-testing/actions/workflows/ci.yml/badge.svg)](https://github.com/Jai-Gog[![CI](https://github.com/Jai-Gogineni/ecommerce-ai-agent-testing/actions/workflows/ci.yml/badge.svg)](https://github.SE)[![CI](https:tt[![CI](https://github.com/Jai-Gogineni/ecommerce-ai-agent-testinD{T[![CI](htt
                                                                                    to                                                                           --       s?}
    J -->|Yes| K[✓ Green]
    J -->|No| L[✗ Report Failure]
```

## What We Test

| Scenario | What the agent should do |
|----------|--------------------------|
| "What promotions today?" | Call `get_todays_promotions`, return active codes + discounts |
| "Show me new arrivals" | Call `get_new_arrivals`, list recent products with prices |
| "Is X in stock?" | Call `check_stock`, confirm availability |
| Out-of-stock product | Suggest alternatives, never say "add to cart" |
| Stale catalog data | Self-heal by re-fetching from tools |

## Quick Start

```bash
git clone https://github.com/Jai-Gogineni/ecommerce-ai-agent-testing.git
cd ecommerce-ai-agent-testing
pip install -r requirements.txt
pytest tests/ -v
```

## Running with Real LLM

```bash
export OPENAI_API_KEY=your-key
python -c "from src.agents.shopping_assistant import create_shopping_agent; agent = create_shopping_agent(); print(agent.invoke({'input': 'What promotions today?'}))"
```

## Project Structure

```
src/
├── agents/          # Shopping assistant agent (LangChain + tools)
├── evaluators/      # Test evaluation framework
└── fixtures/        # Pre-defined test scenarios
tests/               # Pytest suite (runs without LLM via mocks)
```

## Key Design Decisions

- **Mock-first testing** — unit tests use a mock agent so CI runs without API keys
- **Tool validation** — verify the agent calls the right tools for each query
- **Response assertions** — check expected content present AND unwanted content absent
- **Self-healing validation** — test that stale data triggers re-fetch behavior
- **LangChain native** — uses LangChain's agent framework for real-world applicability

## Author

**Jai Gogineni** — [jaigogineni.com](https://jaigogineni.com)
