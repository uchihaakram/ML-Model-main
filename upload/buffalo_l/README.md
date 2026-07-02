# buffalo_l Model Directory

This directory is expected to contain the face recognition model file used by `upload/faceProcessor.py`.

Required file:

- `w600k_r50.onnx`

## How to obtain the model

1. Download the ArcFace ONNX model from the InsightFace repository or release page.
   - Example: https://github.com/deepinsight/insightface/tree/master/model_zoo
2. Place the downloaded file inside this directory:
   - `upload/buffalo_l/w600k_r50.onnx`
3. Restart the FastAPI app.

## Notes

- The app currently does not include the ONNX model binary file because it is large and not part of the source repository.
- If you want to keep the directory in version control, the `__init__.py` file already makes it a Python package.
