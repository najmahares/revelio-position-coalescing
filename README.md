# Position matching

I match profile entries that describe the same job and give them a shared position ID.

## How it works

I start by loading the 32 Parquet files and cleaning up the data. This involves removing invalid dates and exact duplicates within each profile update. I keep the original company and title values, then create normalized versions to use during matching.

With the data ready, I look for earlier entries using four matching keys: company website, company and title, company and start year, and title and start year.

I then compare the candidates using their company, title and employment dates. A match is acceptable to me when the company and title agree, the start date is the same, and the employment dates do not conflict.

Once matched, I process users in date order, in batches of 500. Matched entries keep the same position ID across profile updates, while ambiguous matches and same-update collisions receive new IDs.

The next step I took was building the historical output. I carry each position forward into later profile updates, including updates where it no longer appears in the profile. When new information is available, I update its details and retain previous values for fields that are missing.

The result is saved as `output/coalesced_positions.parquet`. Each row shows a position at a particular profile update and contains 10 columns: `asof_ts`, `user_id`, `company_raw`, `company_linkedin_url`, `title_raw`, `location_raw`, `description`, `startdate`, `enddate`, and `position_id`.

## Running locally

To run the notebook, place the 32 source files in:

```text
revelio-assignment/data/assignment/
```

Then create a virtual environment and install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ipykernel install --user --name position-coalescing --display-name "Position Coalescing"
```

With the environment ready, open `position_coalescing.ipynb`, select the `Position Coalescing` kernel, and run all cells.

## Running with Docker

The same pipeline can also be run with Docker. First, build the image:

```bash
docker build -t position-coalescing .
```

Then provide the input and output directories when running the container:

```bash
docker run --rm -v /path/to/input:/input:ro -v /path/to/output:/output position-coalescing
```

The output is saved as `/output/coalesced_positions.parquet`.

## Matching details

I use the lowest `order_in_profile`, followed by the lowest `observation_id` for a consistent results across runs.

## Technical trade-offs

In this assignment, i use matching rules that help avoid merging different jobs, but that also left some observations to be assigned separate IDs when the available information is not strong enough to be a match.

I only use earlier observations when assigning IDs. This keeps future information out of earlier observations, so that the process is not corrupted at current level.


## What i learnt

I learnt the importance of understanding the data and the problem before deciding how to approach it. I started by looking at how profile entries changed over time and what information was available for matching, so I could build the matching logic around the actual data rather than making assumptions about how positions should look.
