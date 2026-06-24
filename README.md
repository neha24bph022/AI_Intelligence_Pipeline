# AI Intelligence Pipeline

## Overview

An AI-powered multi-domain data ingestion pipeline that collects,
normalizes and enriches information from research papers, startups
and products.

## Features

- Research paper crawler using Arxiv API
- GitHub metrics extraction
- Startup data collection
- Product data collection
- Entity resolution
- LLM based entity extraction
- Structured JSON output

## Tech Stack

Python 3.14

Libraries:
- aiohttp
- BeautifulSoup
- pandas
- requests
- PyGithub
- pydantic

## Architecture

Crawler Layer
↓
Data Extraction
↓
Normalization
↓
Entity Resolution
↓
LLM Enrichment
↓
Structured Output


## Run Project

Activate environment:
