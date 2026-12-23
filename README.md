# Resume Fact Checker

## Problem
When an LLM rewrites a resume bullet, it can invent facts, such as a number, a tool or a leadership role.

## Goal
Rewrite a resume bullet to suit a job, then flag any fact that was not in the original.

## How I will measure it
I will test it on 24 examples with known answers and count:
- invented facts it catches
- correct bullets it flags by mistake