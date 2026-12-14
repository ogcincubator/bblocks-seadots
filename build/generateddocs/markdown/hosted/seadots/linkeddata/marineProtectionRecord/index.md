
# Marine Protection Dataset Record (Schema)

`ogc.hosted.seadots.linkeddata.marineProtectionRecord` *v0.1*

Profile of the GeoDCAT binding of OGC API Records for describing a dataset of marine protections and how to access it, requiring its descriptive metadata, temporal extent, creator and a link to its features.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## Marine Protection Dataset Record

A profile of [OGC API Records](https://github.com/opengeospatial/ogcapi-records), through its GeoDCAT binding, for
describing a dataset of [marine protection features](../marineProtectionFeature).

The profile adds these constraints:

- `type` must be `dataset`.
- `title`, `description`, `keywords`, `contacts`, `license`, `created`, `updated` and `time` are required.
- At least one contact must have the role `creator`.
- At least one link must have `rel: items` and `type: application/geo+json`, giving access to the features.

It also adds `isAccessibleForFree` and `citation`, which have no equivalent in OGC API Records, mapped to `schema.org`
terms from the OGC Cross Domain Model. Other properties inherit their mappings to DCAT and DCTERMS.

### Additions to the inherited context

The context of OGC API Records, inherited through the GeoDCAT binding, does not carry some of the values required here
into RDF. This profile therefore maps these terms, none of which the inherited context defines:

| Term | Maps to | Otherwise |
|------|---------|-----------|
| `dataset` (value of `type`) | `dcat:Dataset` | resolves to a meaningless IRI relative to the base URI |
| `interval` | `time:hasTime`, as an ordered list | the temporal extent is an empty node |
| `organization`, `roles`, `emails` | `vcard:organization-name`, `vcard:role`, `vcard:hasEmail` | contacts retain only their links |

vCard is not part of the OGC Cross Domain Model, but is the range DCAT specifies for `dcat:contactPoint`.

### Mapping from the source catalog entry

The Ocean Data Platform publishes this dataset's [catalog entry](https://api.hubocean.earth/api/public/catalog/v2/jsonld/datasets/a608f54b-75c7-4df9-a3a8-cedbfa391873)
as a `schema:Dataset` in JSON-LD, which is **not** itself an OGC API Records response. The example is a manual mapping
of that entry into a Record, as retrieved on 2026-11-03:

| schema.org | Record |
|------------|--------|
| `@id` | `id` (final path segment), and a `rel: alternate` link |
| `name`, `description`, `keywords` | `properties.title`, `.description`, `.keywords` |
| `dateCreated`, `dateModified` | `properties.created`, `.updated` |
| `license` | `properties.license` as an SPDX identifier, and a `rel: license` link |
| `creator`, `provider`, `maintainer` | `properties.contacts`, using the source property name as the role |
| `temporalCoverage` | `time.interval` |
| `geosparql:hasGeometry` | `geometry`, converted from WKT |
| `distribution` | `properties.formats`, and a `rel: items` link to the items of `contentUrl` |
| `isPartOf` | a `rel: collection` link |
| `url` | a `rel: about` link |
| `isAccessibleForFree`, `citation` | `properties.isAccessibleForFree`, `.citation` |

`spatialCoverage` is not mapped, since it duplicates the extent given by `geosparql:hasGeometry`.

## Examples

### ProtectedSeas Navigator dataset
The [catalog entry](https://api.hubocean.earth/api/public/catalog/v2/jsonld/datasets/a608f54b-75c7-4df9-a3a8-cedbfa391873)
for the ProtectedSeas Navigator dataset, mapped to this profile. The mapping is described above.
#### json
```json
{
  "id": "a608f54b-75c7-4df9-a3a8-cedbfa391873",
  "type": "Feature",
  "conformsTo": [
    "http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core"
  ],
  "time": {
    "interval": [
      "2018-12-31T23:00:00Z",
      "2025-12-29T23:00:00Z"
    ]
  },
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -180.0,
          85.0
        ],
        [
          180.0,
          85.0
        ],
        [
          180.0,
          -85.0
        ],
        [
          -180.0,
          -85.0
        ],
        [
          -180.0,
          85.0
        ]
      ]
    ]
  },
  "properties": {
    "type": "dataset",
    "title": "ProtectedSeas Navigator V2 — Focused: Area-Based Protections",
    "description": "Navigator is the most comprehensive global map of marine life protections, with regulatory information for marine protected areas (MPAs) and marine managed areas (MMAs) worldwide. It catalogs boundary and regulation information for maritime areas that manage the extraction of natural living resources. Navigator enables comparisons through standardized ratings of fishing protection for each area, providing actionable insights into the state of conservation of the global ocean.\n\nThis version refines the dataset by excluding large-scale jurisdictional and fishery management zones (category_type = \"Jurisdictional Authority Area\", \"Fisheries Management Area\") as well as entries classified under country = \"Global\", \"High Seas / International\". The result is a more focused and performant view of localized marine protections. The complete database, which includes all area categories, is linked below.",
    "keywords": [
      "restrictions",
      "conservation",
      "marine protected areas",
      "management",
      "fishing protection",
      "MPA",
      "MPAs"
    ],
    "created": "2025-10-16T12:02:50Z",
    "updated": "2026-11-02T13:55:50Z",
    "license": "CC-BY-4.0",
    "formats": [
      {
        "mediaType": "application/geo+json"
      }
    ],
    "contacts": [
      {
        "organization": "ProtectedSeas",
        "roles": [
          "creator",
          "provider"
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://protectedseas.net/"
          }
        ]
      },
      {
        "organization": "HUB Ocean",
        "roles": [
          "maintainer"
        ],
        "emails": [
          {
            "value": "info@oceandata.earth"
          }
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://www.hubocean.earth/"
          }
        ]
      }
    ],
    "isAccessibleForFree": true,
    "citation": [
      "Navigator Data Download, ProtectedSeas®. Accessed [date] from Ocean Data Platform: https://app.hubocean.earth/catalog/dataset/a608f54b-75c7-4df9-a3a8-cedbfa391873/protectedseas-navigator-v2-focused-area-based-protections"
    ]
  },
  "links": [
    {
      "rel": "items",
      "type": "application/geo+json",
      "href": "https://api.hubocean.earth/api/features/collections/a608f54b-75c7-4df9-a3a8-cedbfa391873/items",
      "title": "Features of this dataset"
    },
    {
      "rel": "alternate",
      "type": "application/ld+json",
      "href": "https://api.hubocean.earth/api/public/catalog/v2/jsonld/datasets/a608f54b-75c7-4df9-a3a8-cedbfa391873",
      "title": "This entry as schema.org JSON-LD"
    },
    {
      "rel": "about",
      "type": "text/html",
      "href": "https://app.hubocean.earth/catalog/dataset/a608f54b-75c7-4df9-a3a8-cedbfa391873",
      "title": "Catalog page"
    },
    {
      "rel": "license",
      "type": "text/html",
      "href": "https://creativecommons.org/licenses/by/4.0/",
      "title": "CC BY 4.0"
    },
    {
      "rel": "collection",
      "type": "application/ld+json",
      "href": "https://api.hubocean.earth/api/public/catalog/v2/jsonld/data-collections/a8228453-d089-433b-90e1-92fe9c2aa7e1",
      "title": "ProtectedSeas Navigator - Global Marine Life Protections"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/linkeddata/marineProtectionRecord/context.jsonld",
  "id": "a608f54b-75c7-4df9-a3a8-cedbfa391873",
  "type": "Feature",
  "conformsTo": [
    "http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core"
  ],
  "time": {
    "interval": [
      "2018-12-31T23:00:00Z",
      "2025-12-29T23:00:00Z"
    ]
  },
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -180.0,
          85.0
        ],
        [
          180.0,
          85.0
        ],
        [
          180.0,
          -85.0
        ],
        [
          -180.0,
          -85.0
        ],
        [
          -180.0,
          85.0
        ]
      ]
    ]
  },
  "properties": {
    "type": "dataset",
    "title": "ProtectedSeas Navigator V2 \u2014 Focused: Area-Based Protections",
    "description": "Navigator is the most comprehensive global map of marine life protections, with regulatory information for marine protected areas (MPAs) and marine managed areas (MMAs) worldwide. It catalogs boundary and regulation information for maritime areas that manage the extraction of natural living resources. Navigator enables comparisons through standardized ratings of fishing protection for each area, providing actionable insights into the state of conservation of the global ocean.\n\nThis version refines the dataset by excluding large-scale jurisdictional and fishery management zones (category_type = \"Jurisdictional Authority Area\", \"Fisheries Management Area\") as well as entries classified under country = \"Global\", \"High Seas / International\". The result is a more focused and performant view of localized marine protections. The complete database, which includes all area categories, is linked below.",
    "keywords": [
      "restrictions",
      "conservation",
      "marine protected areas",
      "management",
      "fishing protection",
      "MPA",
      "MPAs"
    ],
    "created": "2025-10-16T12:02:50Z",
    "updated": "2026-11-02T13:55:50Z",
    "license": "CC-BY-4.0",
    "formats": [
      {
        "mediaType": "application/geo+json"
      }
    ],
    "contacts": [
      {
        "organization": "ProtectedSeas",
        "roles": [
          "creator",
          "provider"
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://protectedseas.net/"
          }
        ]
      },
      {
        "organization": "HUB Ocean",
        "roles": [
          "maintainer"
        ],
        "emails": [
          {
            "value": "info@oceandata.earth"
          }
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://www.hubocean.earth/"
          }
        ]
      }
    ],
    "isAccessibleForFree": true,
    "citation": [
      "Navigator Data Download, ProtectedSeas\u00ae. Accessed [date] from Ocean Data Platform: https://app.hubocean.earth/catalog/dataset/a608f54b-75c7-4df9-a3a8-cedbfa391873/protectedseas-navigator-v2-focused-area-based-protections"
    ]
  },
  "links": [
    {
      "rel": "items",
      "type": "application/geo+json",
      "href": "https://api.hubocean.earth/api/features/collections/a608f54b-75c7-4df9-a3a8-cedbfa391873/items",
      "title": "Features of this dataset"
    },
    {
      "rel": "alternate",
      "type": "application/ld+json",
      "href": "https://api.hubocean.earth/api/public/catalog/v2/jsonld/datasets/a608f54b-75c7-4df9-a3a8-cedbfa391873",
      "title": "This entry as schema.org JSON-LD"
    },
    {
      "rel": "about",
      "type": "text/html",
      "href": "https://app.hubocean.earth/catalog/dataset/a608f54b-75c7-4df9-a3a8-cedbfa391873",
      "title": "Catalog page"
    },
    {
      "rel": "license",
      "type": "text/html",
      "href": "https://creativecommons.org/licenses/by/4.0/",
      "title": "CC BY 4.0"
    },
    {
      "rel": "collection",
      "type": "application/ld+json",
      "href": "https://api.hubocean.earth/api/public/catalog/v2/jsonld/data-collections/a8228453-d089-433b-90e1-92fe9c2aa7e1",
      "title": "ProtectedSeas Navigator - Global Marine Life Protections"
    }
  ]
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix ns1: <http://www.iana.org/assignments/> .
@prefix oa: <http://www.w3.org/ns/oa#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix rec: <https://www.opengis.net/def/ogc-api/records/> .
@prefix schema1: <http://schema.org/> .
@prefix time: <http://www.w3.org/2006/time#> .
@prefix vcard: <http://www.w3.org/2006/vcard/ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://api.hubocean.earth/api/public/catalog/v2/jsonld/datasets/a608f54b-75c7-4df9-a3a8-cedbfa391873> a dcat:Dataset,
        geojson:Feature ;
    dcterms:conformsTo <http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core> ;
    dcterms:created "2025-10-16T12:02:50Z" ;
    dcterms:description """Navigator is the most comprehensive global map of marine life protections, with regulatory information for marine protected areas (MPAs) and marine managed areas (MMAs) worldwide. It catalogs boundary and regulation information for maritime areas that manage the extraction of natural living resources. Navigator enables comparisons through standardized ratings of fishing protection for each area, providing actionable insights into the state of conservation of the global ocean.

This version refines the dataset by excluding large-scale jurisdictional and fishery management zones (category_type = "Jurisdictional Authority Area", "Fisheries Management Area") as well as entries classified under country = "Global", "High Seas / International". The result is a more focused and performant view of localized marine protections. The complete database, which includes all area categories, is linked below.""" ;
    dcterms:modified "2026-11-02T13:55:50Z" ;
    dcterms:temporal [ time:hasTime ( "2018-12-31T23:00:00Z" "2025-12-29T23:00:00Z" ) ] ;
    dcterms:title "ProtectedSeas Navigator V2 — Focused: Area-Based Protections" ;
    schema1:citation "Navigator Data Download, ProtectedSeas®. Accessed [date] from Ocean Data Platform: https://app.hubocean.earth/catalog/dataset/a608f54b-75c7-4df9-a3a8-cedbfa391873/protectedseas-navigator-v2-focused-area-based-protections" ;
    schema1:isAccessibleForFree true ;
    rdfs:seeAlso [ rdfs:label "Features of this dataset" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/items> ;
            oa:hasTarget <https://api.hubocean.earth/api/features/collections/a608f54b-75c7-4df9-a3a8-cedbfa391873/items> ],
        [ rdfs:label "This entry as schema.org JSON-LD" ;
            dcterms:format "application/ld+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <https://api.hubocean.earth/api/public/catalog/v2/jsonld/datasets/a608f54b-75c7-4df9-a3a8-cedbfa391873> ],
        [ rdfs:label "ProtectedSeas Navigator - Global Marine Life Protections" ;
            dcterms:format "application/ld+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/collection> ;
            oa:hasTarget <https://api.hubocean.earth/api/public/catalog/v2/jsonld/data-collections/a8228453-d089-433b-90e1-92fe9c2aa7e1> ],
        [ rdfs:label "Catalog page" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/about> ;
            oa:hasTarget <https://app.hubocean.earth/catalog/dataset/a608f54b-75c7-4df9-a3a8-cedbfa391873> ],
        [ rdfs:label "CC BY 4.0" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/license> ;
            oa:hasTarget <https://creativecommons.org/licenses/by/4.0/> ] ;
    dcat:contactPoint [ rdfs:seeAlso [ dcterms:format "text/html" ;
                    ns1:relation <http://www.iana.org/assignments/relation/about> ;
                    oa:hasTarget <https://www.hubocean.earth/> ] ;
            vcard:hasEmail "info@oceandata.earth" ;
            vcard:organization-name "HUB Ocean" ;
            vcard:role "maintainer" ],
        [ rdfs:seeAlso [ dcterms:format "text/html" ;
                    ns1:relation <http://www.iana.org/assignments/relation/about> ;
                    oa:hasTarget <https://protectedseas.net/> ] ;
            vcard:organization-name "ProtectedSeas" ;
            vcard:role "creator",
                "provider" ] ;
    dcat:keyword "MPA",
        "MPAs",
        "conservation",
        "fishing protection",
        "management",
        "marine protected areas",
        "restrictions" ;
    dcat:license "CC-BY-4.0" ;
    geojson:geometry [ a geojson:Polygon ;
            geojson:coordinates ( ( ( -1.8e+02 8.5e+01 ) ( 1.8e+02 8.5e+01 ) ( 1.8e+02 -8.5e+01 ) ( -1.8e+02 -8.5e+01 ) ( -1.8e+02 8.5e+01 ) ) ) ] ;
    rec:format [ rec:mediaType "application/geo+json" ] .


```


### Seadots record of the Naturvernområder source view (live ArcGIS proxy)
The record served by the Seadots pygeoapi instance (OGC API - Records, collection `seadots-records`, retrieved 2026-12-03) for the OGC API - Features collection that proxies the Miljødirektoratet ArcGIS layer with the source's own properties. Its `items` links give the features; `describedby` links point to the feature profile `protected-area.source-norway-naturvernomrade`; a `related` link points to the record of the EMODnet view. Links point to the test instance (http://localhost:5000); re-export from the deployed instance to update them.
#### json
```json
{
  "id": "no-naturvernomrader",
  "type": "Feature",
  "conformsTo": [
    "http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core"
  ],
  "time": {
    "interval": [
      "1914-11-06T00:00:00Z",
      ".."
    ]
  },
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -9.68,
          57.96
        ],
        [
          34.69,
          57.96
        ],
        [
          34.69,
          81.03
        ],
        [
          -9.68,
          81.03
        ],
        [
          -9.68,
          57.96
        ]
      ]
    ]
  },
  "properties": {
    "type": "dataset",
    "title": "Protected sites in Norway (Naturvernområder) - source view",
    "description": "Protected sites in Norway, Svalbard and Jan Mayen from the Miljødirektoratet dataset Naturvernområder (ArcGIS REST layer vern/MapServer/0), served live through OGC API - Features. Requests are forwarded to the source and the source's own properties are returned unchanged, as profiled by the OGC building block protected-area.source-norway-naturvernomrade. Marine sites are selected with majorEcosystemType (Marin, MarinOgTerrestrisk). The same layer is also available in the EMODnet profile (related record).",
    "keywords": [
      "protected sites",
      "naturvernområder",
      "marine protected areas",
      "Norway",
      "Svalbard",
      "Jan Mayen",
      "IUCN",
      "Miljødirektoratet",
      "live"
    ],
    "themes": [
      {
        "concepts": [
          {
            "id": "ps",
            "title": "Protected sites",
            "url": "http://inspire.ec.europa.eu/theme/ps"
          }
        ],
        "scheme": "http://inspire.ec.europa.eu/theme"
      }
    ],
    "language": {
      "code": "no",
      "name": "Norwegian"
    },
    "contacts": [
      {
        "organization": "Miljødirektoratet (Norwegian Environment Agency)",
        "roles": [
          "creator",
          "owner"
        ],
        "emails": [
          {
            "value": "post@miljodir.no"
          }
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://www.miljodirektoratet.no"
          }
        ]
      },
      {
        "organization": "SeaDOTs project, WP1 Data",
        "roles": [
          "distributor"
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://ogcincubator.github.io/bblocks-seadots/"
          }
        ]
      }
    ],
    "license": "NLOD-2.0",
    "rights": "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Miljødirektoratet",
    "formats": [
      {
        "name": "GeoJSON",
        "mediaType": "application/geo+json"
      },
      {
        "name": "JSON-LD",
        "mediaType": "application/ld+json"
      },
      {
        "name": "HTML",
        "mediaType": "text/html"
      }
    ],
    "externalIds": [
      {
        "scheme": "https://www.geonorge.no/metadata",
        "value": "5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4"
      }
    ],
    "created": "2026-12-03T21:04:49Z",
    "updated": "2026-12-03T21:04:49Z",
    "isAccessibleForFree": true,
    "citation": [
      "Miljødirektoratet: Naturvernområder. Licensed under NLOD 2.0. Retrieved through the SeaDOTs OGC API (http://localhost:5000)."
    ]
  },
  "links": [
    {
      "rel": "license",
      "type": "text/html",
      "href": "https://data.norge.no/nlod/en/2.0",
      "title": "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Miljødirektoratet"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Protected sites, source properties (GeoJSON)",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items?f=json"
    },
    {
      "rel": "items",
      "type": "text/html",
      "title": "Protected sites, source properties (HTML)",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items?f=html"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Protected sites, source properties: major ecosystem type Marin",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items?f=json&majorEcosystemType=Marin"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Protected sites, source properties: major ecosystem type MarinOgTerrestrisk",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items?f=json&majorEcosystemType=MarinOgTerrestrisk"
    },
    {
      "rel": "service",
      "type": "application/json",
      "title": "Collection description",
      "href": "http://localhost:5000/collections/no-naturvernomrader?f=json"
    },
    {
      "rel": "http://www.opengis.net/def/rel/ogc/1.0/queryables",
      "type": "application/schema+json",
      "title": "Queryable properties",
      "href": "http://localhost:5000/collections/no-naturvernomrader/queryables?f=json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Feature profile: OGC building block protected-area.source-norway-naturvernomrade",
      "href": "https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.source-norway-naturvernomrade"
    },
    {
      "rel": "describedby",
      "type": "application/schema+json",
      "title": "Feature profile: JSON Schema",
      "href": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/source-norway-naturvernomrade/schema.json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Source metadata (Geonorge)",
      "href": "https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4"
    },
    {
      "rel": "via",
      "type": "application/json",
      "title": "Source ArcGIS REST layer (Miljødirektoratet)",
      "href": "https://kart.miljodirektoratet.no/arcgis/rest/services/vern/mapserver/0?f=json"
    },
    {
      "rel": "related",
      "type": "application/geo+json",
      "title": "The same layer in the EMODnet profile",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=json"
    },
    {
      "rel": "alternate",
      "type": "application/geo+json",
      "title": "The same dataset as a STAC Item (profile catalog-data)",
      "href": "http://localhost:5000/stac/seadots-stac/naturvernomrader/no-naturvernomrader"
    },
    {
      "type": "application/json",
      "rel": "root",
      "title": "The landing page of this server as JSON",
      "href": "http://localhost:5000?f=json"
    },
    {
      "type": "text/html",
      "rel": "root",
      "title": "The landing page of this server as HTML",
      "href": "http://localhost:5000?f=html"
    },
    {
      "rel": "self",
      "type": "application/geo+json",
      "title": "This document as JSON",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=json"
    },
    {
      "rel": "alternate",
      "type": "application/ld+json",
      "title": "This document as RDF (JSON-LD)",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=jsonld"
    },
    {
      "rel": "alternate",
      "type": "text/html",
      "title": "This document as HTML",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=html"
    },
    {
      "rel": "collection",
      "type": "application/json",
      "title": "Seadots dataset records",
      "href": "http://localhost:5000/collections/seadots-records"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/linkeddata/marineProtectionRecord/context.jsonld",
  "id": "no-naturvernomrader",
  "type": "Feature",
  "conformsTo": [
    "http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core"
  ],
  "time": {
    "interval": [
      "1914-11-06T00:00:00Z",
      ".."
    ]
  },
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -9.68,
          57.96
        ],
        [
          34.69,
          57.96
        ],
        [
          34.69,
          81.03
        ],
        [
          -9.68,
          81.03
        ],
        [
          -9.68,
          57.96
        ]
      ]
    ]
  },
  "properties": {
    "type": "dataset",
    "title": "Protected sites in Norway (Naturvernomr\u00e5der) - source view",
    "description": "Protected sites in Norway, Svalbard and Jan Mayen from the Milj\u00f8direktoratet dataset Naturvernomr\u00e5der (ArcGIS REST layer vern/MapServer/0), served live through OGC API - Features. Requests are forwarded to the source and the source's own properties are returned unchanged, as profiled by the OGC building block protected-area.source-norway-naturvernomrade. Marine sites are selected with majorEcosystemType (Marin, MarinOgTerrestrisk). The same layer is also available in the EMODnet profile (related record).",
    "keywords": [
      "protected sites",
      "naturvernomr\u00e5der",
      "marine protected areas",
      "Norway",
      "Svalbard",
      "Jan Mayen",
      "IUCN",
      "Milj\u00f8direktoratet",
      "live"
    ],
    "themes": [
      {
        "concepts": [
          {
            "id": "ps",
            "title": "Protected sites",
            "url": "http://inspire.ec.europa.eu/theme/ps"
          }
        ],
        "scheme": "http://inspire.ec.europa.eu/theme"
      }
    ],
    "language": {
      "code": "no",
      "name": "Norwegian"
    },
    "contacts": [
      {
        "organization": "Milj\u00f8direktoratet (Norwegian Environment Agency)",
        "roles": [
          "creator",
          "owner"
        ],
        "emails": [
          {
            "value": "post@miljodir.no"
          }
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://www.miljodirektoratet.no"
          }
        ]
      },
      {
        "organization": "SeaDOTs project, WP1 Data",
        "roles": [
          "distributor"
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://ogcincubator.github.io/bblocks-seadots/"
          }
        ]
      }
    ],
    "license": "NLOD-2.0",
    "rights": "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Milj\u00f8direktoratet",
    "formats": [
      {
        "name": "GeoJSON",
        "mediaType": "application/geo+json"
      },
      {
        "name": "JSON-LD",
        "mediaType": "application/ld+json"
      },
      {
        "name": "HTML",
        "mediaType": "text/html"
      }
    ],
    "externalIds": [
      {
        "scheme": "https://www.geonorge.no/metadata",
        "value": "5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4"
      }
    ],
    "created": "2026-12-03T21:04:49Z",
    "updated": "2026-12-03T21:04:49Z",
    "isAccessibleForFree": true,
    "citation": [
      "Milj\u00f8direktoratet: Naturvernomr\u00e5der. Licensed under NLOD 2.0. Retrieved through the SeaDOTs OGC API (http://localhost:5000)."
    ]
  },
  "links": [
    {
      "rel": "license",
      "type": "text/html",
      "href": "https://data.norge.no/nlod/en/2.0",
      "title": "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Milj\u00f8direktoratet"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Protected sites, source properties (GeoJSON)",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items?f=json"
    },
    {
      "rel": "items",
      "type": "text/html",
      "title": "Protected sites, source properties (HTML)",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items?f=html"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Protected sites, source properties: major ecosystem type Marin",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items?f=json&majorEcosystemType=Marin"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Protected sites, source properties: major ecosystem type MarinOgTerrestrisk",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items?f=json&majorEcosystemType=MarinOgTerrestrisk"
    },
    {
      "rel": "service",
      "type": "application/json",
      "title": "Collection description",
      "href": "http://localhost:5000/collections/no-naturvernomrader?f=json"
    },
    {
      "rel": "http://www.opengis.net/def/rel/ogc/1.0/queryables",
      "type": "application/schema+json",
      "title": "Queryable properties",
      "href": "http://localhost:5000/collections/no-naturvernomrader/queryables?f=json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Feature profile: OGC building block protected-area.source-norway-naturvernomrade",
      "href": "https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.source-norway-naturvernomrade"
    },
    {
      "rel": "describedby",
      "type": "application/schema+json",
      "title": "Feature profile: JSON Schema",
      "href": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/source-norway-naturvernomrade/schema.json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Source metadata (Geonorge)",
      "href": "https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4"
    },
    {
      "rel": "via",
      "type": "application/json",
      "title": "Source ArcGIS REST layer (Milj\u00f8direktoratet)",
      "href": "https://kart.miljodirektoratet.no/arcgis/rest/services/vern/mapserver/0?f=json"
    },
    {
      "rel": "related",
      "type": "application/geo+json",
      "title": "The same layer in the EMODnet profile",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=json"
    },
    {
      "rel": "alternate",
      "type": "application/geo+json",
      "title": "The same dataset as a STAC Item (profile catalog-data)",
      "href": "http://localhost:5000/stac/seadots-stac/naturvernomrader/no-naturvernomrader"
    },
    {
      "type": "application/json",
      "rel": "root",
      "title": "The landing page of this server as JSON",
      "href": "http://localhost:5000?f=json"
    },
    {
      "type": "text/html",
      "rel": "root",
      "title": "The landing page of this server as HTML",
      "href": "http://localhost:5000?f=html"
    },
    {
      "rel": "self",
      "type": "application/geo+json",
      "title": "This document as JSON",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=json"
    },
    {
      "rel": "alternate",
      "type": "application/ld+json",
      "title": "This document as RDF (JSON-LD)",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=jsonld"
    },
    {
      "rel": "alternate",
      "type": "text/html",
      "title": "This document as HTML",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=html"
    },
    {
      "rel": "collection",
      "type": "application/json",
      "title": "Seadots dataset records",
      "href": "http://localhost:5000/collections/seadots-records"
    }
  ]
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix ns1: <http://www.iana.org/assignments/> .
@prefix oa: <http://www.w3.org/ns/oa#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix rec: <https://www.opengis.net/def/ogc-api/records/> .
@prefix schema1: <http://schema.org/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix thns: <https://w3id.org/ogc/stac/themes/> .
@prefix time: <http://www.w3.org/2006/time#> .
@prefix vcard: <http://www.w3.org/2006/vcard/ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<http://localhost:5000/collections/seadots-records/items/no-naturvernomrader> a dcat:Dataset,
        geojson:Feature ;
    dcterms:conformsTo <http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core> ;
    dcterms:created "2026-12-03T21:04:49Z" ;
    dcterms:description "Protected sites in Norway, Svalbard and Jan Mayen from the Miljødirektoratet dataset Naturvernområder (ArcGIS REST layer vern/MapServer/0), served live through OGC API - Features. Requests are forwarded to the source and the source's own properties are returned unchanged, as profiled by the OGC building block protected-area.source-norway-naturvernomrade. Marine sites are selected with majorEcosystemType (Marin, MarinOgTerrestrisk). The same layer is also available in the EMODnet profile (related record)." ;
    dcterms:modified "2026-12-03T21:04:49Z" ;
    dcterms:temporal [ time:hasTime ( "1914-11-06T00:00:00Z" ".." ) ] ;
    dcterms:title "Protected sites in Norway (Naturvernområder) - source view" ;
    schema1:citation "Miljødirektoratet: Naturvernområder. Licensed under NLOD 2.0. Retrieved through the SeaDOTs OGC API (http://localhost:5000)." ;
    schema1:isAccessibleForFree true ;
    rdfs:seeAlso [ rdfs:label "The same dataset as a STAC Item (profile catalog-data)" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <http://localhost:5000/stac/seadots-stac/naturvernomrader/no-naturvernomrader> ],
        [ rdfs:label "Protected sites, source properties (GeoJSON)" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/items> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader/items?f=json> ],
        [ rdfs:label "Protected sites, source properties: major ecosystem type Marin" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/items> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader/items?f=json&majorEcosystemType=Marin> ],
        [ rdfs:label "Protected sites, source properties: major ecosystem type MarinOgTerrestrisk" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/items> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader/items?f=json&majorEcosystemType=MarinOgTerrestrisk> ],
        [ rdfs:label "The same layer in the EMODnet profile" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/related> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=json> ],
        [ rdfs:label "This document as JSON" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/self> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=json> ],
        [ rdfs:label "Seadots dataset records" ;
            dcterms:format "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/collection> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records> ],
        [ rdfs:label "The landing page of this server as JSON" ;
            dcterms:format "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/root> ;
            oa:hasTarget <http://localhost:5000?f=json> ],
        [ rdfs:label "Collection description" ;
            dcterms:format "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/service> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader?f=json> ],
        [ rdfs:label "Source ArcGIS REST layer (Miljødirektoratet)" ;
            dcterms:format "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/via> ;
            oa:hasTarget <https://kart.miljodirektoratet.no/arcgis/rest/services/vern/mapserver/0?f=json> ],
        [ rdfs:label "This document as RDF (JSON-LD)" ;
            dcterms:format "application/ld+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=jsonld> ],
        [ rdfs:label "Feature profile: JSON Schema" ;
            dcterms:format "application/schema+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/describedby> ;
            oa:hasTarget <https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/source-norway-naturvernomrade/schema.json> ],
        [ rdfs:label "Queryable properties" ;
            dcterms:format "application/schema+json" ;
            ns1:relation <http://www.opengis.net/def/rel/ogc/1.0/queryables> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader/queryables?f=json> ],
        [ rdfs:label "This document as HTML" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=html> ],
        [ rdfs:label "Feature profile: OGC building block protected-area.source-norway-naturvernomrade" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/describedby> ;
            oa:hasTarget <https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.source-norway-naturvernomrade> ],
        [ rdfs:label "Source metadata (Geonorge)" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/describedby> ;
            oa:hasTarget <https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4> ],
        [ rdfs:label "Protected sites, source properties (HTML)" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/items> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader/items?f=html> ],
        [ rdfs:label "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Miljødirektoratet" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/license> ;
            oa:hasTarget <https://data.norge.no/nlod/en/2.0> ],
        [ rdfs:label "The landing page of this server as HTML" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/root> ;
            oa:hasTarget <http://localhost:5000?f=html> ] ;
    dcat:contactPoint [ rdfs:seeAlso [ dcterms:format "text/html" ;
                    ns1:relation <http://www.iana.org/assignments/relation/about> ;
                    oa:hasTarget <https://www.miljodirektoratet.no> ] ;
            vcard:hasEmail "post@miljodir.no" ;
            vcard:organization-name "Miljødirektoratet (Norwegian Environment Agency)" ;
            vcard:role "creator",
                "owner" ],
        [ rdfs:seeAlso [ dcterms:format "text/html" ;
                    ns1:relation <http://www.iana.org/assignments/relation/about> ;
                    oa:hasTarget <https://ogcincubator.github.io/bblocks-seadots/> ] ;
            vcard:organization-name "SeaDOTs project, WP1 Data" ;
            vcard:role "distributor" ] ;
    dcat:keyword "IUCN",
        "Jan Mayen",
        "Miljødirektoratet",
        "Norway",
        "Svalbard",
        "live",
        "marine protected areas",
        "naturvernområder",
        "protected sites" ;
    dcat:license "NLOD-2.0" ;
    dcat:rights "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Miljødirektoratet" ;
    geojson:geometry [ a geojson:Polygon ;
            geojson:coordinates ( ( ( -9.68e+00 5.796e+01 ) ( 3.469e+01 5.796e+01 ) ( 3.469e+01 8.103e+01 ) ( -9.68e+00 8.103e+01 ) ( -9.68e+00 5.796e+01 ) ) ) ] ;
    rec:format [ rec:mediaType "application/geo+json" ;
            rec:name "GeoJSON" ],
        [ rec:mediaType "application/ld+json" ;
            rec:name "JSON-LD" ],
        [ rec:mediaType "text/html" ;
            rec:name "HTML" ] ;
    rec:language [ skos:prefLabel "Norwegian" ;
            rec:languageCode "no" ] ;
    rec:scopedIdentifier [ rec:id "5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4" ;
            rec:scheme "https://www.geonorge.no/metadata" ] ;
    rec:themes [ thns:concepts <http://inspire.ec.europa.eu/theme/ps> ;
            thns:scheme "http://inspire.ec.europa.eu/theme" ] .

<http://inspire.ec.europa.eu/theme/ps> dcterms:title "Protected sites" ;
    thns:id "ps"^^xsd:string .


```


### Seadots record of the Naturvernområder EMODnet view (live, transformed by a building block)
The record served by the Seadots pygeoapi instance (OGC API - Records, collection `seadots-records`, retrieved 2026-12-03) for the OGC API - Features collection that serves the same live layer transformed into the profile `protected-area.emodnet-nationally-designated-area`. A `prov:wasDerivedFrom` link points to the record of the source view, and `describedby` links to the target profile and to the transform. Links point to the test instance (http://localhost:5000); re-export from the deployed instance to update them.
#### json
```json
{
  "id": "no-naturvernomrader-emodnet-nda",
  "type": "Feature",
  "conformsTo": [
    "http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core"
  ],
  "time": {
    "interval": [
      "1914-11-06T00:00:00Z",
      ".."
    ]
  },
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -9.68,
          57.96
        ],
        [
          34.69,
          57.96
        ],
        [
          34.69,
          81.03
        ],
        [
          -9.68,
          81.03
        ],
        [
          -9.68,
          57.96
        ]
      ]
    ]
  },
  "properties": {
    "type": "dataset",
    "title": "Norwegian marine protected sites - EMODnet nationally designated areas view",
    "description": "The marine protected sites of the Miljødirektoratet dataset Naturvernområder, transformed on request from the live source into the EMODnet nationallydesignatedareas attribute set, as profiled by the OGC building block protected-area.emodnet-nationally-designated-area. The transform (to-emodnet-nationally-designated-area of protected-area.source-norway-naturvernomrade) maps verneform to the EEA designation type, recodes IUCN category and ecosystem, converts the area to hectares and keeps sites not yet reported to the EEA with natdaid null. Nothing is stored: every response is computed from the source.",
    "keywords": [
      "nationally designated areas",
      "CDDA",
      "EMODnet",
      "marine protected areas",
      "Norway",
      "IUCN",
      "EEA designation type",
      "transformed",
      "live"
    ],
    "themes": [
      {
        "concepts": [
          {
            "id": "ps",
            "title": "Protected sites",
            "url": "http://inspire.ec.europa.eu/theme/ps"
          }
        ],
        "scheme": "http://inspire.ec.europa.eu/theme"
      }
    ],
    "language": {
      "code": "no",
      "name": "Norwegian"
    },
    "contacts": [
      {
        "organization": "Miljødirektoratet (Norwegian Environment Agency)",
        "roles": [
          "creator",
          "owner"
        ],
        "emails": [
          {
            "value": "post@miljodir.no"
          }
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://www.miljodirektoratet.no"
          }
        ]
      },
      {
        "organization": "SeaDOTs project, WP1 Data",
        "roles": [
          "processor",
          "distributor"
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://ogcincubator.github.io/bblocks-seadots/"
          }
        ]
      }
    ],
    "license": "NLOD-2.0",
    "rights": "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Miljødirektoratet",
    "formats": [
      {
        "name": "GeoJSON",
        "mediaType": "application/geo+json"
      },
      {
        "name": "JSON-LD",
        "mediaType": "application/ld+json"
      },
      {
        "name": "HTML",
        "mediaType": "text/html"
      }
    ],
    "externalIds": [
      {
        "scheme": "https://www.geonorge.no/metadata",
        "value": "5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4"
      }
    ],
    "created": "2026-12-03T21:04:49Z",
    "updated": "2026-12-03T21:04:49Z",
    "isAccessibleForFree": true,
    "citation": [
      "Miljødirektoratet: Naturvernområder. Licensed under NLOD 2.0. Retrieved through the SeaDOTs OGC API (http://localhost:5000)."
    ]
  },
  "links": [
    {
      "rel": "license",
      "type": "text/html",
      "href": "https://data.norge.no/nlod/en/2.0",
      "title": "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Miljødirektoratet"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Marine protected sites, EMODnet properties (GeoJSON)",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=json"
    },
    {
      "rel": "items",
      "type": "text/html",
      "title": "Marine protected sites, EMODnet properties (HTML)",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=html"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Marine protected sites, EMODnet properties: national parks (designatio NO01)",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=json&designatio=NO01"
    },
    {
      "rel": "service",
      "type": "application/json",
      "title": "Collection description",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda?f=json"
    },
    {
      "rel": "http://www.opengis.net/def/rel/ogc/1.0/queryables",
      "type": "application/schema+json",
      "title": "Queryable properties",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/queryables?f=json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Feature profile: OGC building block protected-area.emodnet-nationally-designated-area",
      "href": "https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.emodnet-nationally-designated-area"
    },
    {
      "rel": "describedby",
      "type": "application/schema+json",
      "title": "Feature profile: JSON Schema",
      "href": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/schema.json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Transform to-emodnet-nationally-designated-area (OGC building block protected-area.source-norway-naturvernomrade)",
      "href": "https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.source-norway-naturvernomrade"
    },
    {
      "rel": "http://www.w3.org/ns/prov#wasDerivedFrom",
      "type": "application/geo+json",
      "title": "Derived from: the source view",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Source metadata (Geonorge)",
      "href": "https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4"
    },
    {
      "rel": "alternate",
      "type": "application/geo+json",
      "title": "The same dataset as a STAC Item (profile catalog-data)",
      "href": "http://localhost:5000/stac/seadots-stac/naturvernomrader/no-naturvernomrader-emodnet-nda"
    },
    {
      "type": "application/json",
      "rel": "root",
      "title": "The landing page of this server as JSON",
      "href": "http://localhost:5000?f=json"
    },
    {
      "type": "text/html",
      "rel": "root",
      "title": "The landing page of this server as HTML",
      "href": "http://localhost:5000?f=html"
    },
    {
      "rel": "self",
      "type": "application/geo+json",
      "title": "This document as JSON",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=json"
    },
    {
      "rel": "alternate",
      "type": "application/ld+json",
      "title": "This document as RDF (JSON-LD)",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=jsonld"
    },
    {
      "rel": "alternate",
      "type": "text/html",
      "title": "This document as HTML",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=html"
    },
    {
      "rel": "collection",
      "type": "application/json",
      "title": "Seadots dataset records",
      "href": "http://localhost:5000/collections/seadots-records"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/linkeddata/marineProtectionRecord/context.jsonld",
  "id": "no-naturvernomrader-emodnet-nda",
  "type": "Feature",
  "conformsTo": [
    "http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core"
  ],
  "time": {
    "interval": [
      "1914-11-06T00:00:00Z",
      ".."
    ]
  },
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -9.68,
          57.96
        ],
        [
          34.69,
          57.96
        ],
        [
          34.69,
          81.03
        ],
        [
          -9.68,
          81.03
        ],
        [
          -9.68,
          57.96
        ]
      ]
    ]
  },
  "properties": {
    "type": "dataset",
    "title": "Norwegian marine protected sites - EMODnet nationally designated areas view",
    "description": "The marine protected sites of the Milj\u00f8direktoratet dataset Naturvernomr\u00e5der, transformed on request from the live source into the EMODnet nationallydesignatedareas attribute set, as profiled by the OGC building block protected-area.emodnet-nationally-designated-area. The transform (to-emodnet-nationally-designated-area of protected-area.source-norway-naturvernomrade) maps verneform to the EEA designation type, recodes IUCN category and ecosystem, converts the area to hectares and keeps sites not yet reported to the EEA with natdaid null. Nothing is stored: every response is computed from the source.",
    "keywords": [
      "nationally designated areas",
      "CDDA",
      "EMODnet",
      "marine protected areas",
      "Norway",
      "IUCN",
      "EEA designation type",
      "transformed",
      "live"
    ],
    "themes": [
      {
        "concepts": [
          {
            "id": "ps",
            "title": "Protected sites",
            "url": "http://inspire.ec.europa.eu/theme/ps"
          }
        ],
        "scheme": "http://inspire.ec.europa.eu/theme"
      }
    ],
    "language": {
      "code": "no",
      "name": "Norwegian"
    },
    "contacts": [
      {
        "organization": "Milj\u00f8direktoratet (Norwegian Environment Agency)",
        "roles": [
          "creator",
          "owner"
        ],
        "emails": [
          {
            "value": "post@miljodir.no"
          }
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://www.miljodirektoratet.no"
          }
        ]
      },
      {
        "organization": "SeaDOTs project, WP1 Data",
        "roles": [
          "processor",
          "distributor"
        ],
        "links": [
          {
            "rel": "about",
            "type": "text/html",
            "href": "https://ogcincubator.github.io/bblocks-seadots/"
          }
        ]
      }
    ],
    "license": "NLOD-2.0",
    "rights": "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Milj\u00f8direktoratet",
    "formats": [
      {
        "name": "GeoJSON",
        "mediaType": "application/geo+json"
      },
      {
        "name": "JSON-LD",
        "mediaType": "application/ld+json"
      },
      {
        "name": "HTML",
        "mediaType": "text/html"
      }
    ],
    "externalIds": [
      {
        "scheme": "https://www.geonorge.no/metadata",
        "value": "5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4"
      }
    ],
    "created": "2026-12-03T21:04:49Z",
    "updated": "2026-12-03T21:04:49Z",
    "isAccessibleForFree": true,
    "citation": [
      "Milj\u00f8direktoratet: Naturvernomr\u00e5der. Licensed under NLOD 2.0. Retrieved through the SeaDOTs OGC API (http://localhost:5000)."
    ]
  },
  "links": [
    {
      "rel": "license",
      "type": "text/html",
      "href": "https://data.norge.no/nlod/en/2.0",
      "title": "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Milj\u00f8direktoratet"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Marine protected sites, EMODnet properties (GeoJSON)",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=json"
    },
    {
      "rel": "items",
      "type": "text/html",
      "title": "Marine protected sites, EMODnet properties (HTML)",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=html"
    },
    {
      "rel": "items",
      "type": "application/geo+json",
      "title": "Marine protected sites, EMODnet properties: national parks (designatio NO01)",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=json&designatio=NO01"
    },
    {
      "rel": "service",
      "type": "application/json",
      "title": "Collection description",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda?f=json"
    },
    {
      "rel": "http://www.opengis.net/def/rel/ogc/1.0/queryables",
      "type": "application/schema+json",
      "title": "Queryable properties",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/queryables?f=json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Feature profile: OGC building block protected-area.emodnet-nationally-designated-area",
      "href": "https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.emodnet-nationally-designated-area"
    },
    {
      "rel": "describedby",
      "type": "application/schema+json",
      "title": "Feature profile: JSON Schema",
      "href": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/schema.json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Transform to-emodnet-nationally-designated-area (OGC building block protected-area.source-norway-naturvernomrade)",
      "href": "https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.source-norway-naturvernomrade"
    },
    {
      "rel": "http://www.w3.org/ns/prov#wasDerivedFrom",
      "type": "application/geo+json",
      "title": "Derived from: the source view",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=json"
    },
    {
      "rel": "describedby",
      "type": "text/html",
      "title": "Source metadata (Geonorge)",
      "href": "https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4"
    },
    {
      "rel": "alternate",
      "type": "application/geo+json",
      "title": "The same dataset as a STAC Item (profile catalog-data)",
      "href": "http://localhost:5000/stac/seadots-stac/naturvernomrader/no-naturvernomrader-emodnet-nda"
    },
    {
      "type": "application/json",
      "rel": "root",
      "title": "The landing page of this server as JSON",
      "href": "http://localhost:5000?f=json"
    },
    {
      "type": "text/html",
      "rel": "root",
      "title": "The landing page of this server as HTML",
      "href": "http://localhost:5000?f=html"
    },
    {
      "rel": "self",
      "type": "application/geo+json",
      "title": "This document as JSON",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=json"
    },
    {
      "rel": "alternate",
      "type": "application/ld+json",
      "title": "This document as RDF (JSON-LD)",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=jsonld"
    },
    {
      "rel": "alternate",
      "type": "text/html",
      "title": "This document as HTML",
      "href": "http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=html"
    },
    {
      "rel": "collection",
      "type": "application/json",
      "title": "Seadots dataset records",
      "href": "http://localhost:5000/collections/seadots-records"
    }
  ]
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix ns1: <http://www.iana.org/assignments/> .
@prefix oa: <http://www.w3.org/ns/oa#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix rec: <https://www.opengis.net/def/ogc-api/records/> .
@prefix schema1: <http://schema.org/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix thns: <https://w3id.org/ogc/stac/themes/> .
@prefix time: <http://www.w3.org/2006/time#> .
@prefix vcard: <http://www.w3.org/2006/vcard/ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda> a dcat:Dataset,
        geojson:Feature ;
    dcterms:conformsTo <http://www.opengis.net/spec/ogcapi-records-1/1.0/req/record-core> ;
    dcterms:created "2026-12-03T21:04:49Z" ;
    dcterms:description "The marine protected sites of the Miljødirektoratet dataset Naturvernområder, transformed on request from the live source into the EMODnet nationallydesignatedareas attribute set, as profiled by the OGC building block protected-area.emodnet-nationally-designated-area. The transform (to-emodnet-nationally-designated-area of protected-area.source-norway-naturvernomrade) maps verneform to the EEA designation type, recodes IUCN category and ecosystem, converts the area to hectares and keeps sites not yet reported to the EEA with natdaid null. Nothing is stored: every response is computed from the source." ;
    dcterms:modified "2026-12-03T21:04:49Z" ;
    dcterms:temporal [ time:hasTime ( "1914-11-06T00:00:00Z" ".." ) ] ;
    dcterms:title "Norwegian marine protected sites - EMODnet nationally designated areas view" ;
    schema1:citation "Miljødirektoratet: Naturvernområder. Licensed under NLOD 2.0. Retrieved through the SeaDOTs OGC API (http://localhost:5000)." ;
    schema1:isAccessibleForFree true ;
    rdfs:seeAlso [ rdfs:label "The same dataset as a STAC Item (profile catalog-data)" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <http://localhost:5000/stac/seadots-stac/naturvernomrader/no-naturvernomrader-emodnet-nda> ],
        [ rdfs:label "Marine protected sites, EMODnet properties (GeoJSON)" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/items> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=json> ],
        [ rdfs:label "Marine protected sites, EMODnet properties: national parks (designatio NO01)" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/items> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=json&designatio=NO01> ],
        [ rdfs:label "This document as JSON" ;
            dcterms:format "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/self> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=json> ],
        [ rdfs:label "Derived from: the source view" ;
            dcterms:format "application/geo+json" ;
            ns1:relation prov:wasDerivedFrom ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records/items/no-naturvernomrader?f=json> ],
        [ rdfs:label "Seadots dataset records" ;
            dcterms:format "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/collection> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records> ],
        [ rdfs:label "The landing page of this server as JSON" ;
            dcterms:format "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/root> ;
            oa:hasTarget <http://localhost:5000?f=json> ],
        [ rdfs:label "Collection description" ;
            dcterms:format "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/service> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda?f=json> ],
        [ rdfs:label "This document as RDF (JSON-LD)" ;
            dcterms:format "application/ld+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=jsonld> ],
        [ rdfs:label "Feature profile: JSON Schema" ;
            dcterms:format "application/schema+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/describedby> ;
            oa:hasTarget <https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/schema.json> ],
        [ rdfs:label "Queryable properties" ;
            dcterms:format "application/schema+json" ;
            ns1:relation <http://www.opengis.net/def/rel/ogc/1.0/queryables> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/queryables?f=json> ],
        [ rdfs:label "This document as HTML" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <http://localhost:5000/collections/seadots-records/items/no-naturvernomrader-emodnet-nda?f=html> ],
        [ rdfs:label "Feature profile: OGC building block protected-area.emodnet-nationally-designated-area" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/describedby> ;
            oa:hasTarget <https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.emodnet-nationally-designated-area> ],
        [ rdfs:label "Source metadata (Geonorge)" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/describedby> ;
            oa:hasTarget <https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4> ],
        [ rdfs:label "Transform to-emodnet-nationally-designated-area (OGC building block protected-area.source-norway-naturvernomrade)" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/describedby> ;
            oa:hasTarget <https://ogcincubator.github.io/bblocks-seadots/bblock/ogc.hosted.seadots.protected-area.source-norway-naturvernomrade> ],
        [ rdfs:label "Marine protected sites, EMODnet properties (HTML)" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/items> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items?f=html> ],
        [ rdfs:label "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Miljødirektoratet" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/license> ;
            oa:hasTarget <https://data.norge.no/nlod/en/2.0> ],
        [ rdfs:label "The landing page of this server as HTML" ;
            dcterms:format "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/root> ;
            oa:hasTarget <http://localhost:5000?f=html> ] ;
    dcat:contactPoint [ rdfs:seeAlso [ dcterms:format "text/html" ;
                    ns1:relation <http://www.iana.org/assignments/relation/about> ;
                    oa:hasTarget <https://www.miljodirektoratet.no> ] ;
            vcard:hasEmail "post@miljodir.no" ;
            vcard:organization-name "Miljødirektoratet (Norwegian Environment Agency)" ;
            vcard:role "creator",
                "owner" ],
        [ rdfs:seeAlso [ dcterms:format "text/html" ;
                    ns1:relation <http://www.iana.org/assignments/relation/about> ;
                    oa:hasTarget <https://ogcincubator.github.io/bblocks-seadots/> ] ;
            vcard:organization-name "SeaDOTs project, WP1 Data" ;
            vcard:role "distributor",
                "processor" ] ;
    dcat:keyword "CDDA",
        "EEA designation type",
        "EMODnet",
        "IUCN",
        "Norway",
        "live",
        "marine protected areas",
        "nationally designated areas",
        "transformed" ;
    dcat:license "NLOD-2.0" ;
    dcat:rights "Norwegian Licence for Open Government Data (NLOD) 2.0 - attribution: Miljødirektoratet" ;
    geojson:geometry [ a geojson:Polygon ;
            geojson:coordinates ( ( ( -9.68e+00 5.796e+01 ) ( 3.469e+01 5.796e+01 ) ( 3.469e+01 8.103e+01 ) ( -9.68e+00 8.103e+01 ) ( -9.68e+00 5.796e+01 ) ) ) ] ;
    rec:format [ rec:mediaType "application/geo+json" ;
            rec:name "GeoJSON" ],
        [ rec:mediaType "application/ld+json" ;
            rec:name "JSON-LD" ],
        [ rec:mediaType "text/html" ;
            rec:name "HTML" ] ;
    rec:language [ skos:prefLabel "Norwegian" ;
            rec:languageCode "no" ] ;
    rec:scopedIdentifier [ rec:id "5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4" ;
            rec:scheme "https://www.geonorge.no/metadata" ] ;
    rec:themes [ thns:concepts <http://inspire.ec.europa.eu/theme/ps> ;
            thns:scheme "http://inspire.ec.europa.eu/theme" ] .

<http://inspire.ec.europa.eu/theme/ps> dcterms:title "Protected sites" ;
    thns:id "ps"^^xsd:string .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
description: Record describing a dataset of marine protections
allOf:
- $ref: https://ogcincubator.github.io/geodcat-ogcapi-records/build/annotated/geo/geodcat/geodcat-records/schema.yaml
- type: object
  required:
  - time
  properties:
    properties:
      type: object
      required:
      - type
      - title
      - description
      - keywords
      - contacts
      - license
      - created
      - updated
      properties:
        type:
          const: dataset
        keywords:
          minItems: 1
        contacts:
          description: At least one contact must identify the creator of the dataset.
          contains:
            type: object
            required:
            - roles
            properties:
              roles:
                contains:
                  const: creator
        isAccessibleForFree:
          type: boolean
          description: A flag to signal that the dataset is accessible for free.
          x-jsonld-id: http://schema.org/isAccessibleForFree
          x-jsonld-type: http://www.w3.org/2001/XMLSchema#boolean
        citation:
          type: array
          description: The recommended citations for the dataset.
          items:
            type: string
          x-jsonld-id: http://schema.org/citation
          x-jsonld-container: '@set'
    links:
      description: At least one link must give access to the features of the dataset.
      contains:
        type: object
        required:
        - rel
        - type
        properties:
          rel:
            const: items
          type:
            const: application/geo+json
x-jsonld-extra-terms:
  dataset: http://www.w3.org/ns/dcat#Dataset
  interval:
    x-jsonld-id: http://www.w3.org/2006/time#hasTime
    x-jsonld-container: '@list'
  organization: http://www.w3.org/2006/vcard/ns#organization-name
  roles:
    x-jsonld-id: http://www.w3.org/2006/vcard/ns#role
    x-jsonld-container: '@set'
  emails:
    x-jsonld-id: http://www.w3.org/2006/vcard/ns#hasEmail
    x-jsonld-container: '@set'
    x-jsonld-context:
      value: '@value'
x-jsonld-prefixes:
  vcard: http://www.w3.org/2006/vcard/ns#
  schema: http://schema.org/
x-bblocks-metadata:
  itemIdentifier: ogc.hosted.seadots.linkeddata.marineProtectionRecord
  register: https://ogcincubator.github.io/bblocks-seadots/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-10'

```

Links to the schema:

* YAML version: [schema.yaml](https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/linkeddata/marineProtectionRecord/schema.json)
* JSON version: [schema.json](https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/linkeddata/marineProtectionRecord/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "Feature": "geojson:Feature",
    "FeatureCollection": "geojson:FeatureCollection",
    "GeometryCollection": "geojson:GeometryCollection",
    "LineString": "geojson:LineString",
    "MultiLineString": "geojson:MultiLineString",
    "MultiPoint": "geojson:MultiPoint",
    "MultiPolygon": "geojson:MultiPolygon",
    "Point": "geojson:Point",
    "Polygon": "geojson:Polygon",
    "features": {
      "@container": "@set",
      "@id": "geojson:features"
    },
    "type": "@type",
    "id": "@id",
    "properties": "@nest",
    "geometry": {
      "@context": {
        "coordinates": {
          "@container": "@list",
          "@id": "geojson:coordinates"
        }
      },
      "@id": "geojson:geometry"
    },
    "bbox": {
      "@container": "@list",
      "@id": "geojson:bbox"
    },
    "links": {
      "@context": {
        "rel": {
          "@context": {
            "@base": "http://www.iana.org/assignments/relation/"
          },
          "@id": "http://www.iana.org/assignments/relation",
          "@type": "@id"
        },
        "type": "dct:format",
        "hreflang": "dct:language",
        "title": "rdfs:label",
        "length": "dct:extent"
      },
      "@id": "rdfs:seeAlso"
    },
    "conformsTo": {
      "@container": "@set",
      "@id": "dct:conformsTo",
      "@type": "@id"
    },
    "time": "dct:temporal",
    "linkTemplates": {
      "@context": {
        "rel": {
          "@context": {
            "@base": "http://www.iana.org/assignments/relation/"
          },
          "@id": "http://www.iana.org/assignments/relation",
          "@type": "@id"
        },
        "type": "dct:format",
        "hreflang": "dct:language",
        "title": "rdfs:label",
        "length": "dct:extent",
        "uriTemplate": {
          "@type": "xsd:string",
          "@id": "rec:uriTemplate"
        },
        "varBase": "rec:varBase",
        "variables": {
          "@id": "rec:hasVariable",
          "@container": "@index",
          "@index": "dct:identifier"
        }
      },
      "@id": "rec:hasLinkTemplate"
    },
    "created": "dct:created",
    "updated": "dct:modified",
    "title": {
      "@container": "@set",
      "@id": "dct:title"
    },
    "description": {
      "@container": "@set",
      "@id": "dct:description"
    },
    "keywords": {
      "@container": "@set",
      "@id": "dcat:keyword"
    },
    "language": {
      "@id": "rec:language",
      "@context": {
        "code": "rec:languageCode",
        "name": "skos:prefLabel"
      }
    },
    "languages": {
      "@container": "@set",
      "@id": "rec:languages",
      "@context": {
        "code": "rec:languageCode",
        "name": "skos:prefLabel"
      }
    },
    "resourceLanguages": {
      "@container": "@set",
      "@id": "rec:resourceLanguages",
      "@context": {
        "code": "rec:languageCode",
        "name": "skos:prefLabel"
      }
    },
    "externalIds": {
      "@container": "@set",
      "@id": "rec:scopedIdentifier",
      "@context": {
        "scheme": "rec:scheme",
        "value": "rec:id"
      }
    },
    "themes": {
      "@container": "@set",
      "@id": "rec:themes",
      "@context": {
        "concepts": {
          "@id": "thns:concepts",
          "@context": {
            "id": {
              "@type": "xsd:string",
              "@id": "thns:id"
            },
            "url": {
              "@type": "@id",
              "@id": "@id"
            }
          },
          "@container": "@set"
        },
        "scheme": "thns:scheme"
      }
    },
    "formats": {
      "@id": "rec:format",
      "@context": {
        "name": "rec:name",
        "mediaType": "rec:mediaType"
      },
      "@container": "@set",
      "@type": "@id"
    },
    "contacts": {
      "@container": "@set",
      "@id": "dcat:contactPoint",
      "@type": "@id"
    },
    "license": "dcat:license",
    "accessrights": "dct:accessRights",
    "variables": {
      "@container": "@id",
      "@id": "rec:hasVariable",
      "@context": {
        "@base": "http://example.com/variables/",
        "@vocab": "https://www.opengis.net/def/ogc-api/records/"
      }
    },
    "isAccessibleForFree": {
      "@id": "schema:isAccessibleForFree",
      "@type": "xsd:boolean"
    },
    "citation": {
      "@id": "schema:citation",
      "@container": "@set"
    },
    "dataset": "dcat:Dataset",
    "interval": {
      "@id": "w3ctime:hasTime",
      "@container": "@list"
    },
    "organization": "vcard:organization-name",
    "roles": {
      "@id": "vcard:role",
      "@container": "@set"
    },
    "emails": {
      "@id": "vcard:hasEmail",
      "@container": "@set",
      "@context": {
        "value": "@value"
      }
    },
    "href": {
      "@type": "@id",
      "@id": "oa:hasTarget"
    },
    "geojson": "https://purl.org/geojson/vocab#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "oa": "http://www.w3.org/ns/oa#",
    "dct": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "rec": "https://www.opengis.net/def/ogc-api/records/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "owl": "http://www.w3.org/2002/07/owl#",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "w3ctime": "http://www.w3.org/2006/time#",
    "dctype": "http://purl.org/dc/dcmitype/",
    "vcard": "http://www.w3.org/2006/vcard/ns#",
    "prov": "http://www.w3.org/ns/prov#",
    "foaf": "http://xmlns.com/foaf/0.1/",
    "thns": "https://w3id.org/ogc/stac/themes/",
    "schema": "http://schema.org/",
    "rights": "dcat:rights",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/linkeddata/marineProtectionRecord/context.jsonld)

## Sources

* [OGC API - Records](https://github.com/opengeospatial/ogcapi-records)
* [Ocean Data Platform catalog entry (schema.org JSON-LD)](https://api.hubocean.earth/api/public/catalog/v2/jsonld/datasets/a608f54b-75c7-4df9-a3a8-cedbfa391873)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/ogcincubator/bblocks-seadots](https://github.com/ogcincubator/bblocks-seadots)
* Path: `_sources/linkeddata/marineProtectionRecord`

