# Architecture Flowchart

```mermaid
flowchart TD
    %% Define styles
    classDef script fill:#f9f,stroke:#333,stroke-width:2px;
    classDef storage fill:#ff9,stroke:#333,stroke-width:2px;
    classDef process fill:#9cf,stroke:#333,stroke-width:2px;
    classDef viz fill:#9f9,stroke:#333,stroke-width:2px;

    %% Nodes
    A[Data Generation<br/><code>generate_data.py</code>]:::script
    B[(CSV Dataset Storage<br/><code>food_delivery_data.csv</code>)]:::storage
    C[Data Preprocessing<br/>(pandas, numpy)]:::process
    D[EDA & KPI Computation<br/><code>eda_analysis.py</code>]:::process
    E[Visualization<br/>(Plotly / Streamlit Charts)]:::viz
    F[Interactive Streamlit Dashboard<br/><code>app.py</code>]:::viz

    %% Connections
    A -->|Generates synthetic data| B
    B -->|Raw Data| C
    C -->|Cleaned DataFrame| D
    D -->|Metrics & Insights| E
    E -->|Plots & Tables| F
    
    %% Implicit dependencies
    D -.->|Used by| F
```
