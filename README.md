# Gym Starter

A command-line tool that suggests a beginner gym routine from your BMI and age.

## The Problem

Beginners often don't know where to start at the gym. This tool asks for weight, height, and age, then gives a simple starting routine so a new gym-goer has a concrete first plan.

## How It Works

The script asks for weight, height, and age, validates the input, calculates BMI, looks up a beginner plan for that BMI category, and adds an age-specific training note. Each result is saved to a local `history.txt`.

Input -> BMI calculation -> Category -> Plan lookup + age note -> Output and history.txt

![System diagram](diagram.svg)

## Tech Stack

- Language: Python 3
- Libraries: standard library only
- Data storage: local text file (`history.txt`)

## Setup

    git clone https://github.com/vyas-D/gym-starter.git
    cd gym-starter
    python3 gym_starter.py

Example run:

    Weight (kg): 70
    Height (cm): 175
    Age: 25

    BMI: 22.9 (healthy)
    Plan: 3 days/week: 2 strength days (full body) and 1 cardio day (20-30 min jog or bike).
    Note: Increase weight gradually, about every 2 weeks.

## Roadmap

- [x] BMI calculation
- [x] Category-based beginner plans
- [x] Input validation and age-based notes
- [x] Save results to history.txt (Schedule feature)
- [ ] Imperial units (lb/inches)

## Limitations

BMI ignores muscle mass, so the plan is only a rough starting point, not medical advice.

## Demo

[Video walkthrough](https://drive.google.com/file/d/1-Ib8GPAvaYarV9LKYrLeKsQeXpTob3cb/view?usp=sharing)
