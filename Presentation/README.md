# Final presentation

**Created by Bogdan Shalimov; reviewed and approved by teammates Chance Hansen, Anna Reimers and Matthew Lebrecht.** This is our team’s final presentation. Bogdan built the slide deck and visualizations with AI-assisted tooling; shared analytical findings retain team attribution.

Use **[pres_pbs_utah.pdf](visuals/pres_pbs_utah.pdf)**. This is the 15-slide PBS Utah presentation used by the team, with Chance Hansen's name and the Thank you / Q&A closing slide. Alternative presentation versions have been removed from the project.

| File | Purpose |
|---|---|
| [PRESENTATION_GUIDE.md](PRESENTATION_GUIDE.md) | Speaking notes matched to the final PDF pages |
| [DASHBOARD_DEMO_PLAN.md](DASHBOARD_DEMO_PLAN.md) | Three-minute Giving 360 demo following one household |
| [Q_AND_A.md](Q_AND_A.md) | Capacity, model, uncertainty, accounting and deployment answers |
| [PREDICTION_ACCURACY_NOTES.md](PREDICTION_ACCURACY_NOTES.md) | Forecast-error exhibit on PDF page 7 |
| [VISUAL_GALLERY.html](VISUAL_GALLERY.html) | Individual slide gallery |
| [FIGURE_INDEX.md](FIGURE_INDEX.md) | PNG/SVG links, sources and interpretation notes |
| [visuals/pbs_utah/](visuals/pbs_utah/) | 15 PNGs and 15 editable SVGs |
| [data/](data/) | Aggregate plotted values and provenance |
| [final_presentation.json](final_presentation.json) | Selected PDF's SHA-256 and page count |

## Rebuild

From the project root, with [analysis dependencies](../requirements.txt) installed:

```sh
python Presentation/build_visuals.py
# Generate a separate preview without replacing the selected PDF.
python Presentation/build_pbs_pdf.py --output /tmp/pbs_presentation_preview.pdf
# Deliberately replace the final PDF and update its manifest.
python Presentation/build_pbs_pdf.py
```

The builder reads saved donation-value and prediction-accuracy outputs and the shared [PBS palette](../pbs_utah_brand.json). It does not fit models and no longer requires discarded green reference decks. PNGs are 1920 x 1080; the PDF uses vector text/charts at 960 x 540 points. Review a rebuilt deck before committing it.

The current roster and analytical numbers are unchanged by cleanup. Results are synthetic historical comparisons, not promises of future giving or revenue caused by outreach. Household-specific contact checks remain active.
