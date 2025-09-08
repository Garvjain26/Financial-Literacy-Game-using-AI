from llm_utils import get_llm_explanation

scenario = "You received a ₹2,00,000 inheritance."
choice = "Invest in diversified assets"
score = 10

explanation = get_llm_explanation(scenario, choice, score)
print("Generated explanation:\n")
print(explanation)
