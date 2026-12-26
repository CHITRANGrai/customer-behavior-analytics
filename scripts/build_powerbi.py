"""Generate the Customer Behavior Dashboard PBIP project."""

from __future__ import annotations

import json
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PBI = ROOT / "powerbi"
STEM = "customer_behavior_dashboard"
ENTITY = "customer"

PINK = "#E91E8C"
PURPLE = "#7B1FA2"
NAVY = "#1A237E"
BLUE = "#283593"
PAGE_BG = "#F4F5F8"
WHITE = "#FFFFFF"
INK = "#1F2937"
MUTED = "#6B7280"
CARD_BORDER = "#C084FC"

SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.7.0/schema.json"


def gid() -> str:
    return uuid.uuid4().hex[:20]


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def lit(value: str) -> dict:
    return {"expr": {"Literal": {"Value": value}}}


def solid(color: str) -> dict:
    return {"solid": {"color": lit(f"'{color}'")}}


def measure_proj(name: str) -> dict:
    return {
        "field": {"Measure": {"Expression": {"SourceRef": {"Entity": ENTITY}}, "Property": name}},
        "queryRef": f"{ENTITY}.{name}",
        "nativeQueryRef": name,
    }


def column_proj(name: str) -> dict:
    return {
        "field": {"Column": {"Expression": {"SourceRef": {"Entity": ENTITY}}, "Property": name}},
        "queryRef": f"{ENTITY}.{name}",
        "nativeQueryRef": name,
        "active": True,
    }


def container(title: str | None = None, radius: str = "12D") -> dict:
    objects = {
        "background": [
            {
                "properties": {
                    "show": lit("true"),
                    "color": solid(WHITE),
                    "transparency": lit("0D"),
                }
            }
        ],
        "border": [
            {
                "properties": {
                    "show": lit("true"),
                    "color": solid(CARD_BORDER),
                    "radius": lit(radius),
                    "width": lit("1D"),
                }
            }
        ],
        "dropShadow": [
            {
                "properties": {
                    "show": lit("true"),
                    "color": solid("#D8B4FE"),
                    "transparency": lit("70D"),
                    "shadowBlur": lit("8D"),
                    "shadowDistance": lit("2D"),
                }
            }
        ],
        "visualHeader": [{"properties": {"show": lit("false")}}],
        "padding": [
            {
                "properties": {
                    "top": lit("8D"),
                    "bottom": lit("8D"),
                    "left": lit("8D"),
                    "right": lit("8D"),
                }
            }
        ],
    }
    if title:
        objects["title"] = [
            {
                "properties": {
                    "show": lit("true"),
                    "text": lit(f"'{title}'"),
                    "fontColor": solid(PURPLE),
                    "fontSize": lit("12D"),
                    "bold": lit("true"),
                    "alignment": lit("'center'"),
                    "fontFamily": lit("'Segoe UI'"),
                }
            }
        ]
    else:
        objects["title"] = [{"properties": {"show": lit("false")}}]
    return objects


def visual(kind: str, name: str, x: float, y: float, w: float, h: float, query: dict | None, z: int, extra: dict | None = None) -> dict:
    body = {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w, "tabOrder": z},
        "visual": {
            "visualType": kind,
            "drillFilterOtherVisuals": True,
        },
    }
    if query is not None:
        body["visual"]["query"] = query
    if extra:
        body["visual"].update(extra)
    return body


def card(name: str, x: float, y: float, w: float, h: float, measure: str, title: str, z: int) -> dict:
    return visual(
        "card",
        name,
        x,
        y,
        w,
        h,
        {"queryState": {"Values": {"projections": [measure_proj(measure)]}}},
        z,
        {
            "objects": {
                "labels": [
                    {
                        "properties": {
                            "color": solid(PURPLE),
                            "fontSize": lit("28D"),
                            "fontFamily": lit("'Segoe UI Semibold'"),
                            "bold": lit("true"),
                        }
                    }
                ],
                "categoryLabels": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "color": solid(MUTED),
                            "fontSize": lit("11D"),
                        }
                    }
                ],
            },
            "visualContainerObjects": container(title),
        },
    )


def slicer(name: str, x: float, y: float, w: float, h: float, column: str, title: str, orientation: str, z: int) -> dict:
    return visual(
        "slicer",
        name,
        x,
        y,
        w,
        h,
        {"queryState": {"Values": {"projections": [column_proj(column)]}}},
        z,
        {
            "objects": {
                "data": [{"properties": {"mode": lit("'Basic'")}}],
                "general": [{"properties": {"orientation": lit(orientation)}}],
                "selection": [
                    {
                        "properties": {
                            "singleSelect": lit("false"),
                            "selectAllCheckboxEnabled": lit("false"),
                        }
                    }
                ],
                "header": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "text": lit(f"'{title}'"),
                            "fontColor": solid(INK),
                            "bold": lit("true"),
                        }
                    }
                ],
                "items": [
                    {
                        "properties": {
                            "fontColor": solid(INK),
                            "background": solid(WHITE),
                            "outlineColor": solid(CARD_BORDER),
                        }
                    }
                ],
            },
            "visualContainerObjects": container(None, "10D"),
        },
    )


def chart(kind: str, name: str, x: float, y: float, w: float, h: float, category: str, measure: str, title: str, z: int) -> dict:
    return visual(
        kind,
        name,
        x,
        y,
        w,
        h,
        {
            "queryState": {
                "Category": {"projections": [column_proj(category)]},
                "Y": {"projections": [measure_proj(measure)]},
            },
            "sortDefinition": {
                "sort": [{"field": measure_proj(measure)["field"], "direction": "Descending"}]
            },
        },
        z,
        {
            "objects": {
                "legend": [{"properties": {"show": lit("false")}}],
                "dataPoint": [{"properties": {"defaultColor": solid(NAVY)}}],
                "categoryAxis": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "labelColor": solid(INK),
                            "fontSize": lit("10D"),
                        }
                    }
                ],
                "valueAxis": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "labelColor": solid(MUTED),
                            "gridlineShow": lit("true"),
                        }
                    }
                ],
                "labels": [{"properties": {"show": lit("false")}}],
            },
            "visualContainerObjects": container(title),
        },
    )


def donut(name: str, x: float, y: float, w: float, h: float, z: int) -> dict:
    return visual(
        "donutChart",
        name,
        x,
        y,
        w,
        h,
        {
            "queryState": {
                "Category": {"projections": [column_proj("subscription_status")]},
                "Y": {"projections": [measure_proj("Number of Customers")]},
            }
        },
        z,
        {
            "objects": {
                "legend": [{"properties": {"show": lit("false")}}],
                "labels": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "labelStyle": lit("'Category, percent of total'"),
                            "color": solid(INK),
                            "fontSize": lit("10D"),
                        }
                    }
                ],
                "slices": [
                    {
                        "properties": {
                            "fill": solid(NAVY),
                        },
                        "selector": {"data": [{"dataViewWildcard": {"matchingOption": 1}}]},
                    }
                ],
            },
            "visualContainerObjects": container("% of Customers by Subscription Status"),
        },
    )


def header(name: str) -> dict:
    return visual(
        "textbox",
        name,
        16,
        12,
        1468,
        64,
        None,
        0,
        {
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": [
                                {
                                    "horizontalTextAlignment": "center",
                                    "textRuns": [
                                        {
                                            "value": "Customer Behavior Dashboard",
                                            "textStyle": {
                                                "fontFamily": "Segoe UI Semibold",
                                                "fontSize": "24pt",
                                                "fontWeight": "bold",
                                                "color": "#111827",
                                            },
                                        }
                                    ],
                                }
                            ]
                        }
                    }
                ]
            },
            "visualContainerObjects": {
                "background": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "color": solid(PINK),
                            "transparency": lit("0D"),
                        }
                    }
                ],
                "border": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "color": solid(PINK),
                            "radius": lit("10D"),
                        }
                    }
                ],
                "title": [{"properties": {"show": lit("false")}}],
                "visualHeader": [{"properties": {"show": lit("false")}}],
            },
        },
    )


def tmdl_table() -> str:
    columns = [
        ("customer_id", "int64", "none", "0"),
        ("age", "int64", "average", "0"),
        ("gender", "string", "none", None),
        ("item_purchased", "string", "none", None),
        ("category", "string", "none", None),
        ("purchase_amount", "double", "sum", "$#,0.00"),
        ("location", "string", "none", None),
        ("size", "string", "none", None),
        ("color", "string", "none", None),
        ("season", "string", "none", None),
        ("review_rating", "double", "average", "0.00"),
        ("subscription_status", "string", "none", None),
        ("shipping_type", "string", "none", None),
        ("discount_applied", "string", "none", None),
        ("previous_purchases", "int64", "average", "0"),
        ("payment_method", "string", "none", None),
        ("frequency_of_purchases", "string", "none", None),
        ("age_group", "string", "none", None),
        ("purchase_frequency_days", "int64", "average", "0"),
    ]
    measures = [
        ("Number of Customers", "COUNTROWS('customer')", "#,0"),
        ("Average Purchase Amount", "AVERAGE('customer'[purchase_amount])", "$#,0.00"),
        ("Average Review Rating", "AVERAGE('customer'[review_rating])", "0.00"),
        ("Total Revenue", "SUM('customer'[purchase_amount])", "$#,0"),
        ("Total Sales", "COUNTROWS('customer')", "#,0"),
    ]
    lines = ["table customer", f"\tlineageTag: {uuid.uuid4()}", ""]
    for title, expr, fmt in measures:
        quoted = f"'{title}'"
        lines += [
            f"\tmeasure {quoted} = {expr}",
            f'\t\tformatString: {fmt}',
            f"\t\tlineageTag: {uuid.uuid4()}",
            "",
        ]
    for name, dtype, summarize, fmt in columns:
        lines += [
            f"\tcolumn {name}",
            f"\t\tdataType: {dtype}",
            f"\t\tlineageTag: {uuid.uuid4()}",
            f"\t\tsummarizeBy: {summarize}",
            f"\t\tsourceColumn: {name}",
        ]
        if fmt:
            lines.append(f"\t\tformatString: {fmt}")
        lines += ["", "\t\tannotation SummarizationSetBy = Automatic", ""]
    csv_path = str((ROOT / "data" / "customer_behavior_cleaned.csv").resolve()).replace("\\", "\\\\")
    type_pairs = ", ".join(
        '{{"{}", {}}}'.format(
            name,
            {
                "int64": "Int64.Type",
                "double": "type number",
                "string": "type text",
            }[dtype],
        )
        for name, dtype, _, _ in columns
    )
    lines += [
        "\tpartition customer = m",
        "\t\tmode: import",
        "\t\tsource =",
        "\t\t\t\tlet",
        '\t\t\t\t    Mysql = MySQL.Database("localhost", "customer_behavior"),',
        '\t\t\t\t    customer_table = Mysql{[Schema="customer_behavior", Item="customer"]}[Data],',
        f"\t\t\t\t    TypedMysql = Table.TransformColumnTypes(customer_table, {{{type_pairs}}}),",
        f'\t\t\t\t    CsvFallback = Csv.Document(File.Contents("{csv_path}"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),',
        "\t\t\t\t    Promoted = Table.PromoteHeaders(CsvFallback, [PromoteAllScalars=true]),",
        f"\t\t\t\t    TypedCsv = Table.TransformColumnTypes(Promoted, {{{type_pairs}}}),",
        "\t\t\t\t    Typed = try TypedMysql otherwise TypedCsv",
        "\t\t\t\tin",
        "\t\t\t\t    Typed",
        "",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    report = PBI / f"{STEM}.Report"
    model = PBI / f"{STEM}.SemanticModel"
    if PBI.exists():
        for child in PBI.iterdir():
            if child.name.endswith(".pbix"):
                continue
            if child.is_dir():
                for path in sorted(child.rglob("*"), reverse=True):
                    if path.is_file():
                        path.unlink()
                    elif path.is_dir():
                        path.rmdir()
                child.rmdir()
            elif child.suffix in {".pbip"}:
                child.unlink()

    page_id = gid()
    visuals = [
        header(gid()),
        slicer(gid(), 16, 88, 228, 92, "subscription_status", "Subscription Status", "1D", 1),
        slicer(gid(), 16, 188, 228, 92, "gender", "Gender", "1D", 2),
        slicer(gid(), 16, 288, 228, 196, "category", "Category", "0D", 3),
        slicer(gid(), 16, 492, 228, 312, "shipping_type", "Shipping Type", "0D", 4),
        card(gid(), 256, 88, 400, 112, "Number of Customers", "Number of Customers", 5),
        card(gid(), 668, 88, 400, 112, "Average Purchase Amount", "Average Purchase Amount", 6),
        card(gid(), 1080, 88, 404, 112, "Average Review Rating", "Average Review Rating", 7),
        donut(gid(), 256, 212, 400, 292, 8),
        chart("columnChart", gid(), 668, 212, 400, 292, "category", "Total Revenue", "Revenue by Category", 9),
        chart("columnChart", gid(), 1080, 212, 404, 292, "category", "Total Sales", "Sales by Category", 10),
        chart("barChart", gid(), 256, 516, 612, 288, "age_group", "Total Revenue", "Revenue by Age Group", 11),
        chart("barChart", gid(), 880, 516, 604, 288, "age_group", "Total Sales", "Sales by Age Group", 12),
    ]

    write_json(
        PBI / f"{STEM}.pbip",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
            "version": "1.0",
            "artifacts": [{"report": {"path": f"{STEM}.Report"}}],
            "settings": {"enableAutoRecovery": True},
        },
    )
    write_json(
        report / ".platform",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
            "metadata": {"type": "Report", "displayName": "Customer Behavior Dashboard"},
            "config": {"version": "2.0", "logicalId": str(uuid.uuid4())},
        },
    )
    write_json(
        report / "definition.pbir",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
            "version": "4.0",
            "datasetReference": {"byPath": {"path": f"../{STEM}.SemanticModel"}},
        },
    )
    write_json(
        report / "definition" / "version.json",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/versionMetadata/1.0.0/schema.json",
            "version": "2.0.0",
        },
    )
    theme = {
        "name": "Customer Behavior",
        "dataColors": [NAVY, PINK, PURPLE, BLUE, "#5C6BC0", "#F472B6"],
        "background": PAGE_BG,
        "foreground": INK,
        "tableAccent": PURPLE,
        "good": "#15803D",
        "bad": "#B91C1C",
        "neutral": MUTED,
        "textClasses": {
            "title": {"fontFace": "Segoe UI Semibold", "fontSize": 12, "color": PURPLE},
            "header": {"fontFace": "Segoe UI Semibold", "fontSize": 12, "color": INK},
            "label": {"fontFace": "Segoe UI", "fontSize": 10, "color": INK},
            "callout": {"fontFace": "Segoe UI Semibold", "fontSize": 28, "color": PURPLE},
        },
    }
    theme_dir = report / "StaticResources" / "RegisteredResources"
    theme_dir.mkdir(parents=True, exist_ok=True)
    write_json(theme_dir / "CustomerBehaviorTheme.json", theme)
    write_json(PBI / "theme.json", theme)
    write_json(
        report / "definition" / "report.json",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/3.0.0/schema.json",
            "themeCollection": {
                "baseTheme": {
                    "name": "CY24SU10",
                    "reportVersionAtImport": {"visual": "1.8.95", "report": "2.0.95", "page": "1.3.95"},
                    "type": "SharedResources",
                },
                "customTheme": {
                    "name": "CustomerBehaviorTheme.json",
                    "reportVersionAtImport": {"visual": "2.1.0", "report": "2.1.0", "page": "2.0.0"},
                    "type": "RegisteredResources",
                },
            },
            "resourcePackages": [
                {
                    "name": "SharedResources",
                    "type": "SharedResources",
                    "items": [{"name": "CY24SU10", "path": "BaseThemes/CY24SU10.json", "type": "BaseTheme"}],
                },
                {
                    "name": "RegisteredResources",
                    "type": "RegisteredResources",
                    "items": [
                        {
                            "name": "CustomerBehaviorTheme.json",
                            "path": "CustomerBehaviorTheme.json",
                            "type": "CustomTheme",
                        }
                    ],
                },
            ],
            "settings": {
                "useStylableVisualContainerHeader": True,
                "exportDataMode": "AllowSummarized",
                "defaultDrillFilterOtherVisuals": True,
                "useEnhancedTooltips": True,
            },
        },
    )
    write_json(
        report / "definition" / "pages" / "pages.json",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json",
            "pageOrder": [page_id],
            "activePageName": page_id,
        },
    )
    write_json(
        report / "definition" / "pages" / page_id / "page.json",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.0.0/schema.json",
            "name": page_id,
            "displayName": "Customer Behavior Dashboard",
            "displayOption": "FitToPage",
            "width": 1500,
            "height": 820,
            "objects": {
                "background": [
                    {
                        "properties": {
                            "color": solid(PAGE_BG),
                            "transparency": lit("0D"),
                        }
                    }
                ]
            },
        },
    )
    for item in visuals:
        write_json(report / "definition" / "pages" / page_id / "visuals" / item["name"] / "visual.json", item)

    write_json(
        model / ".platform",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
            "metadata": {"type": "SemanticModel", "displayName": "Customer Behavior Dashboard"},
            "config": {"version": "2.0", "logicalId": str(uuid.uuid4())},
        },
    )
    write_json(
        model / "definition.pbism",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
            "version": "4.2",
            "settings": {},
        },
    )
    (model / "definition").mkdir(parents=True, exist_ok=True)
    (model / "definition" / "database.tmdl").write_text("database\n\tcompatibilityLevel: 1606\n", encoding="utf-8")
    (model / "definition" / "model.tmdl").write_text(
        "model Model\n"
        "\tculture: en-US\n"
        "\tdefaultPowerBIDataSourceVersion: powerBI_V3\n"
        "\tsourceQueryCulture: en-US\n"
        "\tdataAccessOptions\n"
        "\t\tlegacyRedirects\n"
        "\t\treturnErrorValuesAsNull\n\n"
        "annotation PBI_QueryOrder = [\"customer\"]\n\n"
        "ref table customer\n",
        encoding="utf-8",
    )
    tables = model / "definition" / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    (tables / "customer.tmdl").write_text(tmdl_table(), encoding="utf-8")
    print(f"Wrote Power BI project under {PBI}")


if __name__ == "__main__":
    main()
