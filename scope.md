# Pathogen simulator: demo design scope

## Goal

A small program you write by hand that simulates one made-up pathogen spreading through one population and plots the result. The demo should be finished in a few weekends. Everything else (host traits, geography, a Plague Inc. style interface) comes after the demo works.

## What the demo does

1. You define a pathogen by filling in a handful of numbers.
2. You run the simulation for a set number of days.
3. The program shows how many people are susceptible, infected and recovered on each day, as a graph.

That is all. If you can change one number, rerun, and see the curve change shape, the demo is a success.

## In scope

- One population of one species, mixed evenly (everyone can meet everyone).
- One pathogen with a few customizable traits.
- A day by day loop.
- A graph of the results with matplotlib.

## Out of scope for the demo

- Age, immunity or other host differences.
- Regions and travel.
- Mutation, treatments, vaccines.
- A graphical interface or saving and loading.
- Randomness (add it in version 2).

## The biology, in plain terms

**Compartments.** Every person is in exactly one state at any time:

- **S (Susceptible):** healthy and can catch the pathogen.
- **I (Infected):** has it and can pass it on.
- **R (Recovered):** got over it and is now immune. Real immunity can fade or be partial, but for the demo treat it as permanent.

The total S + I + R never changes in version 1. If it does, you have a bug.

**Two core rates:**

- **Transmission rate (β, beta):** how fast infection spreads. Roughly, the number of people one infected person infects per day when everyone around them is susceptible.
- **Recovery rate (γ, gamma):** the fraction of infected people who recover each day. It is 1 divided by the average infectious period. If people are infectious for 5 days on average, γ is 0.2.

**R0 (the basic reproduction number)** is β divided by γ. It is the average number of people one infected person infects in a fully susceptible population. If R0 is above 1 the outbreak grows. Below 1 it dies out. Real examples: seasonal flu is roughly 1.3, measles roughly 12 to 18. This single number is the best way to check your pathogen behaves sensibly.

**Why the epidemic peaks and ends.** Infections per day depend on how many infected people meet how many susceptible people. As more people recover, susceptibles run low and each infected person finds fewer people to infect. The curve turns over and falls even though nobody did anything. Seeing this happen in your own program is the main payoff of the demo.

**How one day updates (the logic, not code):**

- New infections = β × (S × I ÷ total population)
- New recoveries = γ × I
- S loses the new infections. I gains the new infections and loses the new recoveries. R gains the new recoveries.

Compute both new numbers from the start of the day values before changing any group, otherwise you get an order of operations bug.

## The pathogen’s customizable traits (version 1)

Keep these as the settings on one pathogen object:

- Name
- Transmissibility (leads to β)
- Infectious period in days (leads to γ)

The simulation settings are separate: population size, number of starting infected (try 1 or 10), and number of days to run.

## Suggested structure

Three small pieces, so you can test each alone:

1. **Pathogen:** a class holding the traits above.
2. **Simulation:** a function or class that holds S, I, R and advances them one day at a time, recording each day’s numbers in lists.
3. **Plot:** takes the recorded lists and draws three lines (S, I, R) against days.

## Build order and checkpoints

1. Print S, I, R for each day in the terminal using hard coded numbers. Check: the total stays constant and I rises then falls.
2. Move the numbers into the Pathogen object. Check: changing β or the infectious period changes the outcome.
3. Plot with matplotlib. Check: you get the classic bell shaped I curve and an S curve that drops and flattens.
4. Sanity tests by hand: set β below γ and confirm no outbreak, then raise it and confirm an outbreak. Try starting with 0 infected and confirm nothing happens.

## Python you need to know

Variables, floats and ints, lists, for loops, functions, one simple class with `__init__`, and importing matplotlib. Nothing more.

## Done when

- You can create two pathogens with different traits and see two clearly different curves.
- You can explain why the epidemic ends before everyone is infected (when R0 is modest).

## Next steps after the demo

- Version 2: add an Exposed stage (SEIR) for the incubation period, and deaths (a lethality trait).
- Add randomness so outbreaks can fizzle out.
- Then host traits, then regions and travel.
