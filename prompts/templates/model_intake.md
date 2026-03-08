# Model Intake Template

Use this template when ingesting a new trading model into the research lab.
Fill in all fields before submitting to the decomposition agent.

---

## Model Intake Form

**model_name**: <!-- Short unique identifier, e.g. xfade_v2 -->

**version**: <!-- Semantic version, e.g. 2.1.0 -->

**classification**: <!-- public / internal / restricted -->

**intake_date**: <!-- YYYY-MM-DD -->

**submitted_by**: <!-- Name / alias -->

---

## Description

<!-- 3-5 paragraph description of the model's overall approach.
     Include: what market(s) it trades, what edge it seeks, how signals are combined. -->

---

## Signal Components

<!-- List each signal component you are aware of. The decomposition agent will
     break these down further, but provide your initial understanding. -->

- **Component 1**:
  - Name:
  - Brief description:
  - Inputs:
  - Known classification:

- **Component 2**:
  - Name:
  - Brief description:
  - Inputs:
  - Known classification:

<!-- Add more as needed -->

---

## Architecture

<!-- How are signals combined?
     e.g., additive linear model, threshold rules, neural net, hierarchical -->

**combination_method**: <!-- additive / multiplicative / threshold / hierarchical / ml -->

**regime_conditioning**: <!-- Is the model regime-conditioned? How? -->

**output_type**: <!-- e.g., edge estimate in ticks, directional probability, position sizing -->

---

## Hard Rules

<!-- List any hard rules / override conditions that bypass the model signal -->

- **Rule 1**:
  - Trigger condition:
  - Action taken:
  - Rationale:

<!-- Add more as needed -->

---

## Known Limitations

<!-- What does the model NOT handle well? Where does it break? -->

- Limitation 1:
- Limitation 2:
- Limitation 3:

---

## Data Requirements

**tick_data_required**: <!-- Yes / No -->

**order_book_levels**: <!-- e.g., top 10 levels -->

**trade_data**: <!-- Yes / No -->

**external_prices**: <!-- List any external instruments required -->

**historical_data_range**: <!-- e.g., 2022-01-01 to present -->

---

## Notes

<!-- Any additional context, caveats, or instructions for the decomposition agent -->
