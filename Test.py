from cProfile import label
import json
import re
from keras.preprocessing import image
import numpy as np
from keras.models import model_from_json
json_file = open('model.json', 'r')
loaded_model_json = json_file.read()
json_file.close()
loaded_model = model_from_json(loaded_model_json)
loaded_model.load_weights("model.h5")
print("model Loaded successfully")
def classify(img_file):
    img_name = img_file
    test_image = image.load_img(img_name, target_size = (128, 128))
    test_image = image.img_to_array(test_image)
    test_image = np.expand_dims(test_image, axis = 0)
    result = loaded_model.predict(test_image)
    classes = {0: 'FIVE', 1: 'FOUR', 2: 'LIKE', 3: 'NONE', 4: 'OK', 5: 'PEACE'}
    label2 = classes[result.argmax()]
    print(label2)

import os
path = 'test'
files =[]
for r, d, f in os.walk(path):
    for file in f:
        if '.jpg' in file:
            print(files)
            files.append(os.path.join(r, file))
for f in files:
    classify(f)
    print('\n')