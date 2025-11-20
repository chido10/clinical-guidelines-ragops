import requests
from pathlib import Path

DOCS = {
    "diabetes": [
        (
            "nice_ng28_type2_diabetes.pdf",
            "https://www.nice.org.uk/guidance/ng28/resources/type-2-diabetes-in-adults-management-pdf-1837338615493",
        ),
    ],
    "cvd": [
        (
            "nice_ng238_cvd_risk_lipid.pdf",
            "https://www.nice.org.uk/guidance/ng238/resources/cardiovascular-disease-risk-assessment-and-reduction-including-lipid-modification-pdf-66143902851781",
        ),
    ],
    "infection_control": [
        (
            "nhs_nipcm_england.pdf",
            "https://www.england.nhs.uk/wp-content/uploads/2022/04/PRN00908-national-infection-prevention-and-control-manual-for-england-v2.10.pdf",
        ),
    ],
    "gcp": [
        (
            "ich_e6r2_gcp_guideline.pdf",
            "https://database.ich.org/sites/default/files/E6_R2_Addendum.pdf",
        ),
    ],
}


def main():
    for topic, docs in DOCS.items():
        for filename, url in docs:
            save_path = Path(f"data/raw/{topic}/{filename}")
            save_path.parent.mkdir(parents=True, exist_ok=True)

            if save_path.exists():
                print(f"✓ Already exists: {filename}")
                continue

            print(f"Downloading {filename}...")
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            save_path.write_bytes(r.content)
            print(f"✓ Saved {filename} to {save_path}")


if __name__ == "__main__":
    main()
