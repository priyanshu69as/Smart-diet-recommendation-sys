import os
import threading


def start_backend():
    os.system(
        "cd Backend && python -m uvicorn main:app --reload"
    )


def start_frontend():
    os.system(
        "cd frontend && npm start"
    )


print("Starting Smart Diet Recommendation System...")


backend_thread = threading.Thread(target=start_backend)
frontend_thread = threading.Thread(target=start_frontend)


backend_thread.start()
frontend_thread.start()


backend_thread.join()
frontend_thread.join()