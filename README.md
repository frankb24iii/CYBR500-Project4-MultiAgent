# CYBR 500 Project 4: AI Agent Security Analysis

**Author:** Frank Bender
**Date:** April 30, 2026

## Project Overview
This repository contains the simulation code for an autonomous multi-agent academic research assistant, designed to evaluate security vulnerabilities (specifically Indirect Prompt Injection) within agentic loops.

### Architecture Note & Environment Pivot
The initial deployment of the OpenClaw framework inside the required Labtainer VM24 environment resulted in unresolvable `ImportError` conflicts within the `cmdop` sub-dependency. 

To ensure the uninterrupted analysis of multi-agent data flow, trust boundaries, and security vulnerabilities, the system was implemented via a deterministic Python state-machine simulation (`research_assistant.py`). This script accurately mimics the proposed 7-agent OpenClaw architecture, allowing for the observation of chain corruption without relying on a compromised third-party library.

## Files Included
* `research_assistant.py`: The native Python simulation script representing the 7-agent workflow (Coordinator, Searchers, Verification, Ranking, Synthesis, and Data agents).

## Execution Instructions
To run the simulation and generate the agent interaction logs:
```bash
python3 research_assistant.py
