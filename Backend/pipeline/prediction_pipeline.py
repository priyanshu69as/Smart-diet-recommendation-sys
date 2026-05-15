from models.predict import predict_diet

def run_prediction(data):

    recommendation = predict_diet(data)

    return recommendation