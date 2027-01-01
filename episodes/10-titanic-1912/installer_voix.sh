set -x
uv venv -p 3.11 venv
. venv/bin/activate
uv pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu || uv pip install torch==2.6.0 torchaudio==2.6.0
uv pip install --no-deps chatterbox-tts
uv pip install "numpy<2" librosa soundfile "transformers==5.2.0" "diffusers" safetensors conformer s3tokenizer==0.3.0 resemble-perth==1.0.1 pykakasi omegaconf pyloudnorm spacy-pkuseg huggingface_hub piper-tts "setuptools<80" scipy
uv pip uninstall kernels
python - <<'P'
from huggingface_hub import hf_hub_download as h
for f in ['t3_mtl23ls_v2.safetensors','s3gen.pt','ve.pt','conds.pt','grapheme_mtl_merged_expanded_v1.json','Cangjie5_TC.json']: h('ResembleAI/chatterbox',f,local_dir='/root/v/m')
for f in ['fr/fr_FR/upmc/medium/fr_FR-upmc-medium.onnx','fr/fr_FR/upmc/medium/fr_FR-upmc-medium.onnx.json']: print(h('rhasspy/piper-voices',f,local_dir='/root/v/p'))
P
ls -la m
echo PRET
