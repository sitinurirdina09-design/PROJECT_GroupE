

import json
import subprocess
import sys

import matplotlib

matplotlib.use("Agg")

import fetch_data
from src import analyse, clean, config, load_check, visualise


def log(stage: str, rows: int) -> None:
    """Print one line for each pipeline stage."""
    print(f"{stage:<34} {rows:>8,} rows")


def main(render: bool = True) -> None:
    # Stage 2: Download and read raw data.
    fetch_data.fetch_all(config.RAW_DIR)

    raw = load_check.read_raw()
    log("read raw file", len(raw))

    # Stage 3: Check and clean data.
    checks = load_check.check_raw(raw)

    config.TABLES_DIR.mkdir(parents=True, exist_ok=True)
    checks.to_csv(config.TABLES_DIR / "checks.csv", index=False)

    load_check.stop_if_failed(checks)
    print(f"{'data checks passed':<34} {len(checks):>8} of {len(checks)}")

    deaths = clean.clean(raw)

    config.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    deaths.to_csv(config.PROCESSED_FILE, index=False)
    log("cleaned death dataset", len(deaths))

    # Stage 4: Analysis tables.
    annual = analyse.annual_deaths(deaths)
    state = analyse.state_deaths(deaths)
    gender = analyse.gender_comparison(deaths)
    rates = analyse.state_death_rates(deaths)
    district = analyse.district_death_rates(deaths)

    annual.to_csv(config.TABLES_DIR / "annual_deaths.csv", index=False)
    state.to_csv(config.TABLES_DIR / "state_deaths.csv", index=False)
    gender.to_csv(config.TABLES_DIR / "gender_comparison.csv", index=False)
    rates.to_csv(config.TABLES_DIR / "state_death_rates.csv", index=False)
    district.to_csv(config.TABLES_DIR / "district_death_rates.csv", index=False)

    log("table annual_deaths", len(annual))
    log("table state_deaths", len(state))
    log("table gender_comparison", len(gender))
    log("table state_death_rates", len(rates))
    log("table district_death_rates", len(district))

    numbers = analyse.headline(deaths)

    (config.TABLES_DIR / "headline.json").write_text(
        json.dumps(numbers, indent=2) + "\n",
        encoding="utf-8",
    )

    # Stage 5: Create and save graphs.
    figures = {
        "annual_deaths": visualise.plot_annual_deaths(annual),
        "state_deaths": visualise.plot_state_deaths(state),
        "gender_comparison": visualise.plot_gender_comparison(gender),
        "district_death_rates": visualise.plot_district_death_rates(district),
        "deaths_vs_rate": visualise.plot_deaths_vs_rate(state, rates),
    }

    for name, fig in figures.items():
        visualise.save_figure(fig, config.FIGURES_DIR / f"{name}.png")
    print(f"{'figures saved':<34} {len(figures):>8}")

    # Stage 6: Render the Quarto product page.
    if render:
        page = config.PRODUCT_DIR / config.PRODUCT

        try:
            subprocess.run(["quarto", "render", str(page)], check=True)
        except FileNotFoundError:
            sys.exit(
                "Quarto was not found. Install Quarto or run "
                "python run_all.py --no-render"
            )

        print(f"Product written to {page.with_suffix('.html')}")


if __name__ == "__main__":
    main(render="--no-render" not in sys.argv)
