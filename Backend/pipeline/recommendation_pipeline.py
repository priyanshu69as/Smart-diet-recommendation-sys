from pipeline.diet_plan_pipeline import get_diet_plan

def generate_response(recommendation):

    diet_plan = get_diet_plan(recommendation)

    return {

        "recommendation": recommendation,

        "diet_plan": diet_plan
    }


