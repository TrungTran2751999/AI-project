# import base64
# import cv2
# import insightface
# from insightface.app import FaceAnalysis
# import numpy as np

# app = FaceAnalysis(name="buffalo_l")  # model phổ biến
# app.prepare(ctx_id=0, det_size=(640, 640))

# def analyze_face(base64_image: str):
#     # if "," in base64_string:
#     #     base64_string = base64_string.split(",")[1]

#     img_bytes = base64.b64decode(base64_image)

#     np_arr = np.frombuffer(img_bytes, np.uint8)
#     img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
#     faces = app.get(img)

#     face = faces[0]
#     embedding = face.embedding
#     return embedding 