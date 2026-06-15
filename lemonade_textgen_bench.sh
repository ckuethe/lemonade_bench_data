#!/bin/bash

AZ="--auto-pull"
BZ="--backend vulkan --backend rocm"
CZ="--ctx-size 4096 --ctx-size 8192 --ctx-size 32768"
DX="-$(date +%s)-$$"

# Benchmark the text generation models 4B or less
# Bonsai is cool, they can be an exception. These
# smaller models should fit on any ol' GPU...

curl --silent -o sysinfo${DX}.json http://localhost:13305/v1/system-info

lemonade bench ${AZ} ${BZ} ${CZ} \
	--output lmbench${DX}.json \
	Bonsai-1.7B-gguf \
	Bonsai-4B-gguf \
	Bonsai-8B-gguf \
	Gemma-3-4b-it-GGUF \
	Gemma-4-E2B-it-GGUF \
	Gemma-4-E4B-it-GGUF \
	granite-4.0-h-tiny-GGUF \
	Jan-nano-128k-GGUF \
	Jan-v1-4B-GGUF \
	LFM2-1.2B-GGUF \
	LFM2.5-1.2B-Instruct-GGUF \
	Llama-3.2-1B-Instruct-GGUF \
	Llama-3.2-3B-Instruct-GGUF \
	Ministral-3-3B-Instruct-2512-GGUF \
	Tiny-Test-Model-GGUF \
	Phi-4-mini-instruct-GGUF \
	PromptBridge-0.6b-Alpha-GGUF \
	Qwen2.5-Omni-3B-GGUF \
	Qwen2.5-VL-3B-Instruct-GGUF \
	Qwen3-0.6B-GGUF \
	Qwen3-1.7B-GGUF \
	Qwen3-4B-GGUF \
	Qwen3-4B-Instruct-2507-GGUF \
	Qwen3.5-0.8B-GGUF \
	Qwen3.5-2B-GGUF \
	Qwen3.5-4B-GGUF \
	Qwen3.5-4B-MTP-GGUF \
	Qwen3-VL-4B-Instruct-GGUF \
	SmolLM3-3B-GGUF \
	| tee -a lmbench${DX}.txt
