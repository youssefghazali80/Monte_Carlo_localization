# Monte Carlo Localization for Mobile Robots

A Python and Jupyter Notebook exercise exploring probabilistic robot localization with odometry and 2D laser scans. Monte Carlo localization represents the robot's pose belief as particles in a known occupancy map.

**Implementation status:** work in progress. The single-particle odometry motion model and observation-likelihood calculation are present. The low-variance resampler, full localization loop and vectorized extensions still contain unfinished exercise placeholders. The entire notebook is therefore not yet runnable from start to finish.

## Approach

1. Initialize candidate poses in the map.
2. Sample each pose using noisy odometry increments.
3. Score the predicted poses using laser-range endpoints and the likelihood map.
4. Normalize the resulting particle weights and resample.
5. Repeat for successive measurements and visualize the estimated pose distribution.

Steps 4–5 and the vectorized implementation are the remaining implementation work.

## Repository layout

| Path | Description |
| --- | --- |
| [ex6.ipynb](ex6.ipynb) | Exercise notebook: data exploration, motion and observation models, resampling, localization and vectorization experiments. |
| [ex6.py](ex6.py) | Algorithms and visualization helpers. |
| [dataset_mit_csail.p](dataset_mit_csail.p) | Bundled exercise dataset with map, odometry and laser observations. |
| [members.txt](members.txt) | Original exercise team information. |
| [tests/](tests/) | Regression checks for the implemented motion model. |

The notebook references a differential-drive robot dataset with a 2D laser scanner. The dataset includes the occupancy image, likelihood map, noisy and ground-truth odometry, and laser measurements. Python pickle files can execute code when loaded; only load the dataset if you trust its origin.

## Setup

~~~bash
git clone https://github.com/youssefghazali80/Monte_Carlo_localization.git
cd Monte_Carlo_localization
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell (instead of source):
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
~~~

Open `ex6.ipynb` in JupyterLab from the repository root and select the environment's Python kernel. Run the initial data exploration and motion/observation-model cells individually. Later cells require the unfinished resampling and localization functions.

The visualization helpers are designed to write GIF animations and final-state PNG images once the localization loop is completed. The benchmark helper resolves its dataset relative to the Python module instead of a machine-specific absolute path.

## Validation

~~~bash
python -m unittest discover -s tests -v
~~~

The included tests cover deterministic, zero-noise odometry motion. They do not validate the unfinished localization or benchmarking functions.

## Next steps

- Complete and validate the low-variance resampling algorithm.
- Implement the sequential particle-filter loop and normalize weights robustly.
- Complete the vectorized motion, transform, observation and resampling functions.
- Compare sequential and vectorized accuracy and runtime on the same inputs.
