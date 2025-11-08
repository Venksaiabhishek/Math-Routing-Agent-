import json
from pydantic import BaseModel, Field, ValidationError

class MathSolution(BaseModel):
    steps: list[str] = Field(..., description="Stepwise explanation")
    final_answer: str = Field(..., description="Final result")

raw_output_str = json.dumps({
    "steps": ["Add 2 and 3.", "Result is 5."],
    "final_answer": "5"
})

try:
    # Pydantic v2
    solution = MathSolution.model_validate_json(raw_output_str)
    print("Valid output")

except ValidationError as e:
    print(f"Validation errors: {e.errors()}")