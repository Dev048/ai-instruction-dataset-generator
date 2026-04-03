# AI Instruction Dataset Generator

A synthetic data generation pipeline for creating high-quality instruction–response datasets for supervised fine-tuning (SFT) of large language models.

The system leverages LLMs to generate, validate, filter, and curate instruction datasets, simulating real-world data pipelines used in modern AI training workflows.

---

# Overview

This project implements an end-to-end **LLM-driven dataset generation pipeline** that:

• expands topics using LLMs
• generates instruction–response pairs
• validates structured outputs
• removes duplicates
• evaluates quality using an LLM critic
• produces a clean dataset for fine-tuning

---

# Motivation

High-quality instruction datasets are critical for training modern LLMs.

However:

• manual dataset creation is slow
• scaling requires automation
• quality control is non-trivial

This project demonstrates how to build a **scalable synthetic dataset pipeline**, similar to those used in:

• instruction tuning (SFT)
• preference learning pipelines
• data-centric AI workflows

---

# Features

• LLM-based instruction generation
• Topic expansion via LLMs
• Structured JSON validation
• Duplicate filtering
• LLM-as-a-judge (critic model)
• Dataset balancing via topic-aware sampling
• Modular pipeline architecture

---

# Pipeline Architecture

The system follows a multi-stage data generation and filtering pipeline:

```mermaid id="9xk6v2"
flowchart TD

A[Seed Topics]

A --> B[Topic Expansion (LLM)]

B --> C[Topic Pool]

C --> D[Instruction Generator (LLM)]

D --> E[JSON Validation]

E --> F[Deduplication]

F --> G[Quality Critic (LLM)]

G --> H[Dataset Storage]
```

---

# System Design

The pipeline is composed of modular components:

**Topic Expansion**
Expands seed topics into a diverse topic pool using LLMs.

**Generator**
Produces instruction–response pairs conditioned on topics.

**Validation Layer**
Ensures outputs conform to structured JSON format.

**Deduplication Layer**
Removes repeated or highly similar samples.

**Critic (LLM-as-Judge)**
Evaluates sample quality and filters low-quality outputs.

**Storage Layer**
Persists the final dataset in structured format.

---

# Project Structure

```id="t1nt8n"
ai_research_dataset_generator/

config.py           # Configuration parameters
llm_client.py       # LLM interface
generator.py        # Instruction generation
critic.py           # Quality evaluation
topics.py           # Topic expansion
utils.py            # Helpers
pipeline.py         # Orchestration

dataset.json        # Generated dataset
```

---

# Installation

```bash id="4t0z2r"
pip install openai tqdm
```

---

# Usage

Run the full pipeline:

```bash id="7q7v5x"
python pipeline.py
```

The system will generate a dataset and store it in:

```id="8k0vfi"
dataset.json
```

---

# Example Output

```json id="pk9k4t"
{
  "instruction": "Explain how transformers work.",
  "response": "Transformers are neural network architectures that rely on self-attention mechanisms to process sequential data..."
}
```

---

# Key Concepts Demonstrated

• Synthetic dataset generation for LLM training
• LLM-as-a-judge evaluation
• Data quality control pipelines
• Topic-based dataset balancing
• Modular AI system design

---

# Applications

• Instruction fine-tuning (SFT)
• Domain-specific dataset creation
• Rapid prototyping of training datasets
• Data pipeline experimentation

---

# Future Improvements

• Async / parallel generation
• Embedding-based semantic deduplication
• Dataset scoring and ranking
• Multi-domain dataset scaling

---

# License

This project is released under the MIT License.
