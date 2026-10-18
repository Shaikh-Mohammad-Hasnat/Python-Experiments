# Python Experiments

A scratchpad for small experiments. They are not polished projects, just ideas I wanted to test.

| Folder / file | What it explores |
|---|---|
| `ascii_binary_conversion.py` | String to ASCII codes to 8-bit binary and back, in small functions. |
| `qr_data_transfer/` | Sending a file through QR codes: `qr_trans.py` splits a PDF into chunks of about 1000 bytes and renders each chunk as a QR code. The receiving side is not written yet. `thre.py` is a webcam blue-threshold test. Put your own `test.pdf` next to the script. |
| `audio_bit_encoding/` | Encoding a text message as bits and then as audio tones in a `.wav` file (`Sound.py`, `prac.ipynb`). The frequencies are still placeholders, so it does not yet produce a decodable signal. This one is unfinished. |

Run any script with `python <file>`. Most need `pip install numpy opencv-python qrcode matplotlib`.

Things that grew into their own repos:
- [Digital-Image-Processing](https://github.com/Shaikh-Mohammad-Hasnat/Digital-Image-Processing)
- [OpenCV-Vision-Lab](https://github.com/Shaikh-Mohammad-Hasnat/OpenCV-Vision-Lab)
- [Gesture-Gamepad](https://github.com/Shaikh-Mohammad-Hasnat/Gesture-Gamepad)
- [ASCII-Video-Filters](https://github.com/Shaikh-Mohammad-Hasnat/ASCII-Video-Filters)

## Author
Shaikh Mohammad Hasnat, [GitHub](https://github.com/Shaikh-Mohammad-Hasnat), [LinkedIn](https://www.linkedin.com/in/shaikh-mohammad-hasnat-698a08335)
