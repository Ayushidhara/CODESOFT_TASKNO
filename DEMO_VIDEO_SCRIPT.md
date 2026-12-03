# Task 5 demo video script

**Suggested length:** 2–3 minutes.

1. Explain the two stages: Haar Cascade detects face regions, and LBPH
   classifies an enrolled crop.
2. With consenting participants only, run `python capture_faces.py --name
   "Alex" --count 30`; press Space to collect samples.
3. Run `python train_model.py`, then `python recognize_faces.py`.
4. Show the prediction and press `q` to quit. Do not show non-consenting
   bystanders or publish their images.
5. State that this educational prototype is not secure authentication and is
   sensitive to lighting and pose.
