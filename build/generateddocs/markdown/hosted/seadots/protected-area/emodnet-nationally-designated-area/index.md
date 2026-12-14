
# EMODnet-compliant nationally designated area (Schema)

`ogc.hosted.seadots.protected-area.emodnet-nationally-designated-area` *v0.1*

GeoJSON Feature profile reproducing the 36-attribute schema of the EMODnet Human Activities layer emodnet:nationallydesignatedareas (EEA Nationally Designated Areas) with unchanged field names and types. Target profile for publishing Norwegian protected sites (Miljødirektoratet Naturvernområder) through OGC API - Features in EMODnet form.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# EMODnet-compliant nationally designated area

Target profile that reproduces the EMODnet Human Activities layer
`emodnet:nationallydesignatedareas`. EMODnet serves the EEA *Nationally
Designated Areas* dataset (formerly CDDA) in this layer, filtered to coastal and
marine sites (`coast_mar = 1`). A feature that validates against this profile has
the same 36 attribute names and primitive types as a feature from the EMODnet WFS
(`outputFormat=application/json`). A client, notebook or GIS style written for
EMODnet therefore reads it unchanged.

## Conformance rules beyond the JSON schema

1. **Complete attribute set.** Every attribute is present, and unknown values are `null`.
   Additional attributes are not allowed, so the source's national fields (e.g.
   `verneforskrift`) must not leak into the EMODnet view. They stay on the source
   collection, which is linked from the view (see `api-collection`).
2. **EMODnet encodings, not national ones.** `majorecosy`, `iucncatego` and
   `iucndesc` use EMODnet's English literals. `designatio` uses EEA designation type
   codes (`NO05`), which the JSON-LD context lifts to
   `http://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue/NO05`.
3. **One feature per site** as a (Multi)Polygon in CRS84. `geomtype` is `polygon`.
4. **Derived measures are computed as EMODnet computes them.**
   - `sitearea` is in hectares.
   - `marinearea` is the marine share in per cent.
   - `shape_leng` / `shape_area` are planar measures on the lon/lat coordinates
     (degrees / square degrees).
5. **Feature id.** The feature id is `natdaid`. Sites not yet reported to the EEA
   (`natdaid` null) get `<countrycod>-<nationalid>`. Such features are *valid but not yet
   reconcilable* with EMODnet, and the view flags them (see the Norwegian source profile).

## Attributes that cannot come from a national source

EMODnet copies some attributes from the EEA reporting chain (Reportnet). A national
source does not carry them. The Seadots view fills them as follows and documents this
in the collection metadata:

| Attribute | EMODnet meaning | Value in the Seadots view |
|---|---|---|
| `id` | EEA database row id | `null` |
| `metadata_v` | Reportnet dataset snapshot URL | URL of the source dataset metadata record (e.g. the Geonorge record) |
| `metadata_b` | Reportnet snapshot date | Retrieval date of the source data |
| `metadata_s`, `metadata_f` | Reportnet validation status and flag | `null`, because no EEA validation has happened |
| `versionid`, `psversioni`, `metadata_1`, `iucnlink` | usually empty in EMODnet | `null` |

For JSON-LD, the context scopes the EMODnet attribute `id` to `pa:eeaRowId`, so it
does not collide with the feature's `@id`.

## Examples

### Tauterryggen marine protected area as published by EMODnet
A real record from the EMODnet Human Activities WFS (`nationalid = VV00003080`, retrieved 30 Sep 2026), used as the golden target for the Norwegian transform. All attribute values are verbatim. The geometry is the site's WGS 84 bounding box (from the Miljødirektoratet service), not the true boundary, so `shape_leng` and `shape_area` (which EMODnet computed on the true boundary) do not match it.

#### json
```json
{
  "type": "Feature",
  "id": 555560034,
  "geometry": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            10.457511907153181,
            63.54449862545976
          ],
          [
            10.70521663732499,
            63.54449862545976
          ],
          [
            10.70521663732499,
            63.610169044894384
          ],
          [
            10.457511907153181,
            63.610169044894384
          ],
          [
            10.457511907153181,
            63.54449862545976
          ]
        ]
      ]
    ]
  },
  "properties": {
    "natdaid": 555560034,
    "countrycod": "NO",
    "country": "Norway",
    "regioncode": "NO",
    "sitename": "Tauterryggen",
    "legalfound": 2013,
    "localid": "VV00003080",
    "namespace": "http://www.miljodirektoratet.no/naturbase",
    "versionid": null,
    "metadata_v": "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite",
    "metadata_b": "2026-04-07",
    "metadata_s": "valid",
    "metadata_f": "A",
    "metadata_1": null,
    "geomtype": "polygon",
    "id": 1147327,
    "coast_mar": 1,
    "nationalid": "VV00003080",
    "designated": "Designated site",
    "designatio": "NO05",
    "iucncatego": "notReported",
    "iucndesc": "Not reported",
    "iucnlink": null,
    "sitearea": 4377.56,
    "majorecosy": "Marine",
    "marinearea": 100,
    "spatialdat": "public",
    "spatialres": "Scale larger 100K",
    "pslocalid": "VV00003080",
    "psnamespac": "http://www.miljodirektoratet.no/naturbase",
    "psversioni": null,
    "remark": null,
    "shape_leng": 0.60349362,
    "shape_area": 0.00790442
  }
}
```

#### jsonld
```jsonld
{
  "@context": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/context.jsonld",
  "type": "Feature",
  "id": 555560034,
  "geometry": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            10.457511907153181,
            63.54449862545976
          ],
          [
            10.70521663732499,
            63.54449862545976
          ],
          [
            10.70521663732499,
            63.610169044894384
          ],
          [
            10.457511907153181,
            63.610169044894384
          ],
          [
            10.457511907153181,
            63.54449862545976
          ]
        ]
      ]
    ]
  },
  "properties": {
    "natdaid": 555560034,
    "countrycod": "NO",
    "country": "Norway",
    "regioncode": "NO",
    "sitename": "Tauterryggen",
    "legalfound": 2013,
    "localid": "VV00003080",
    "namespace": "http://www.miljodirektoratet.no/naturbase",
    "versionid": null,
    "metadata_v": "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite",
    "metadata_b": "2026-04-07",
    "metadata_s": "valid",
    "metadata_f": "A",
    "metadata_1": null,
    "geomtype": "polygon",
    "_emodnetRowId": 1147327,
    "coast_mar": 1,
    "nationalid": "VV00003080",
    "designated": "Designated site",
    "designatio": "NO05",
    "iucncatego": "notReported",
    "iucndesc": "Not reported",
    "iucnlink": null,
    "sitearea": 4377.56,
    "majorecosy": "Marine",
    "marinearea": 100,
    "spatialdat": "public",
    "spatialres": "Scale larger 100K",
    "pslocalid": "VV00003080",
    "psnamespac": "http://www.miljodirektoratet.no/naturbase",
    "psversioni": null,
    "remark": null,
    "shape_leng": 0.60349362,
    "shape_area": 0.00790442
  }
}
```

#### ttl
```ttl
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix eea-desig: <http://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix pa: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/> .
@prefix pa-country: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/country/> .
@prefix pa-iucn: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/iucn/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<file:///github/workspace/555560034> a geojson:Feature ;
    dcterms:identifier "VV00003080" ;
    geojson:geometry [ a geojson:MultiPolygon ;
            geojson:coordinates ( ( ( ( 1.045751e+01 6.35445e+01 ) ( 1.070522e+01 6.35445e+01 ) ( 1.070522e+01 6.361017e+01 ) ( 1.045751e+01 6.361017e+01 ) ( 1.045751e+01 6.35445e+01 ) ) ) ) ] ;
    schema:addressCountry pa-country:NO ;
    pa:coastalOrMarine 1 ;
    pa:countryName "Norway" ;
    pa:designationStatus "Designated site" ;
    pa:designationType eea-desig:NO05 ;
    pa:eeaRowId 1147327 ;
    pa:eeaSiteId 555560034 ;
    pa:geometryType "polygon" ;
    pa:identifierNamespace "http://www.miljodirektoratet.no/naturbase" ;
    pa:iucnCategory pa-iucn:notReported ;
    pa:iucnCategoryLabel "Not reported" ;
    pa:legalFoundationYear "2013"^^xsd:gYear ;
    pa:majorEcosystemType "Marine" ;
    pa:marineAreaPercent 1e+02 ;
    pa:nationalSiteId "VV00003080" ;
    pa:protectedSiteLocalId "VV00003080" ;
    pa:protectedSiteNamespace "http://www.miljodirektoratet.no/naturbase" ;
    pa:regionCode "NO" ;
    pa:reportingDataset "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite" ;
    pa:reportingDate "2026-04-07" ;
    pa:reportingFlag "A" ;
    pa:reportingStatus "valid" ;
    pa:shapeAreaSquareDegrees 7.90442e-03 ;
    pa:shapeLengthDegrees 6.034936e-01 ;
    pa:siteAreaHectares 4.37756e+03 ;
    pa:siteName "Tauterryggen" ;
    pa:spatialDataAccess "public" ;
    pa:spatialResolution "Scale larger 100K" .


```


### EMODnet reference records for Tauterryggen and Møysalen
The EMODnet nationallydesignatedareas records for VV00003080 and VV00002196 (retrieved 30 Sep 2026), used as the reconciliation reference of the Norwegian transform (`emodnetReference`). The Møysalen record carries the EEA reporting-chain error described in `protected-area.source-norway-naturvernomrade`.

#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "id": 555560034,
      "geometry": {
        "type": "MultiPolygon",
        "coordinates": [
          [
            [
              [
                10.457511907153181,
                63.54449862545976
              ],
              [
                10.70521663732499,
                63.54449862545976
              ],
              [
                10.70521663732499,
                63.610169044894384
              ],
              [
                10.457511907153181,
                63.610169044894384
              ],
              [
                10.457511907153181,
                63.54449862545976
              ]
            ]
          ]
        ]
      },
      "properties": {
        "natdaid": 555560034,
        "countrycod": "NO",
        "country": "Norway",
        "regioncode": "NO",
        "sitename": "Tauterryggen",
        "legalfound": 2013,
        "localid": "VV00003080",
        "namespace": "http://www.miljodirektoratet.no/naturbase",
        "versionid": null,
        "metadata_v": "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite",
        "metadata_b": "2026-04-07",
        "metadata_s": "valid",
        "metadata_f": "A",
        "metadata_1": null,
        "geomtype": "polygon",
        "id": 1147327,
        "coast_mar": 1,
        "nationalid": "VV00003080",
        "designated": "Designated site",
        "designatio": "NO05",
        "iucncatego": "notReported",
        "iucndesc": "Not reported",
        "iucnlink": null,
        "sitearea": 4377.56,
        "majorecosy": "Marine",
        "marinearea": 100,
        "spatialdat": "public",
        "spatialres": "Scale larger 100K",
        "pslocalid": "VV00003080",
        "psnamespac": "http://www.miljodirektoratet.no/naturbase",
        "psversioni": null,
        "remark": null,
        "shape_leng": 0.60349362,
        "shape_area": 0.00790442
      }
    },
    {
      "type": "Feature",
      "id": 183144,
      "geometry": {
        "type": "MultiPolygon",
        "coordinates": [
          [
            [
              [
                15.40355857131027,
                68.47523840481642
              ],
              [
                15.670743627821489,
                68.47523840481642
              ],
              [
                15.670743627821489,
                68.54736979208998
              ],
              [
                15.40355857131027,
                68.54736979208998
              ],
              [
                15.40355857131027,
                68.47523840481642
              ]
            ]
          ]
        ]
      },
      "properties": {
        "natdaid": 183144,
        "countrycod": "NO",
        "country": "Norway",
        "regioncode": "NO",
        "sitename": "Møysalen",
        "legalfound": 2003,
        "localid": "VV00002196",
        "namespace": "http://www.miljodirektoratet.no/naturbase",
        "versionid": null,
        "metadata_v": "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite",
        "metadata_b": "2026-04-07",
        "metadata_s": "valid",
        "metadata_f": "A",
        "metadata_1": null,
        "geomtype": "polygon",
        "id": 1150571,
        "coast_mar": 1,
        "nationalid": "VV00002196",
        "designated": "Designated site",
        "designatio": "NO02",
        "iucncatego": "V",
        "iucndesc": "Protected Landscape/ Seascape",
        "iucnlink": null,
        "sitearea": 5132.7,
        "majorecosy": "Marine and terrestrial",
        "marinearea": 8.69,
        "spatialdat": "public",
        "spatialres": "Scale larger 100K",
        "pslocalid": "VV00002196",
        "psnamespac": "http://www.miljodirektoratet.no/naturbase",
        "psversioni": null,
        "remark": null,
        "shape_leng": 0.70769049,
        "shape_area": 0.0112638
      }
    }
  ]
}
```

#### jsonld
```jsonld
{
  "@context": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/context.jsonld",
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "id": 555560034,
      "geometry": {
        "type": "MultiPolygon",
        "coordinates": [
          [
            [
              [
                10.457511907153181,
                63.54449862545976
              ],
              [
                10.70521663732499,
                63.54449862545976
              ],
              [
                10.70521663732499,
                63.610169044894384
              ],
              [
                10.457511907153181,
                63.610169044894384
              ],
              [
                10.457511907153181,
                63.54449862545976
              ]
            ]
          ]
        ]
      },
      "properties": {
        "natdaid": 555560034,
        "countrycod": "NO",
        "country": "Norway",
        "regioncode": "NO",
        "sitename": "Tauterryggen",
        "legalfound": 2013,
        "localid": "VV00003080",
        "namespace": "http://www.miljodirektoratet.no/naturbase",
        "versionid": null,
        "metadata_v": "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite",
        "metadata_b": "2026-04-07",
        "metadata_s": "valid",
        "metadata_f": "A",
        "metadata_1": null,
        "geomtype": "polygon",
        "_emodnetRowId": 1147327,
        "coast_mar": 1,
        "nationalid": "VV00003080",
        "designated": "Designated site",
        "designatio": "NO05",
        "iucncatego": "notReported",
        "iucndesc": "Not reported",
        "iucnlink": null,
        "sitearea": 4377.56,
        "majorecosy": "Marine",
        "marinearea": 100,
        "spatialdat": "public",
        "spatialres": "Scale larger 100K",
        "pslocalid": "VV00003080",
        "psnamespac": "http://www.miljodirektoratet.no/naturbase",
        "psversioni": null,
        "remark": null,
        "shape_leng": 0.60349362,
        "shape_area": 0.00790442
      }
    },
    {
      "type": "Feature",
      "id": 183144,
      "geometry": {
        "type": "MultiPolygon",
        "coordinates": [
          [
            [
              [
                15.40355857131027,
                68.47523840481642
              ],
              [
                15.670743627821489,
                68.47523840481642
              ],
              [
                15.670743627821489,
                68.54736979208998
              ],
              [
                15.40355857131027,
                68.54736979208998
              ],
              [
                15.40355857131027,
                68.47523840481642
              ]
            ]
          ]
        ]
      },
      "properties": {
        "natdaid": 183144,
        "countrycod": "NO",
        "country": "Norway",
        "regioncode": "NO",
        "sitename": "M\u00f8ysalen",
        "legalfound": 2003,
        "localid": "VV00002196",
        "namespace": "http://www.miljodirektoratet.no/naturbase",
        "versionid": null,
        "metadata_v": "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite",
        "metadata_b": "2026-04-07",
        "metadata_s": "valid",
        "metadata_f": "A",
        "metadata_1": null,
        "geomtype": "polygon",
        "_emodnetRowId": 1150571,
        "coast_mar": 1,
        "nationalid": "VV00002196",
        "designated": "Designated site",
        "designatio": "NO02",
        "iucncatego": "V",
        "iucndesc": "Protected Landscape/ Seascape",
        "iucnlink": null,
        "sitearea": 5132.7,
        "majorecosy": "Marine and terrestrial",
        "marinearea": 8.69,
        "spatialdat": "public",
        "spatialres": "Scale larger 100K",
        "pslocalid": "VV00002196",
        "psnamespac": "http://www.miljodirektoratet.no/naturbase",
        "psversioni": null,
        "remark": null,
        "shape_leng": 0.70769049,
        "shape_area": 0.0112638
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix eea-desig: <http://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix pa: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/> .
@prefix pa-country: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/country/> .
@prefix pa-iucn: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/iucn/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<file:///github/workspace/183144> a geojson:Feature ;
    dcterms:identifier "VV00002196" ;
    geojson:geometry [ a geojson:MultiPolygon ;
            geojson:coordinates ( ( ( ( 1.540356e+01 6.847524e+01 ) ( 1.567074e+01 6.847524e+01 ) ( 1.567074e+01 6.854737e+01 ) ( 1.540356e+01 6.854737e+01 ) ( 1.540356e+01 6.847524e+01 ) ) ) ) ] ;
    schema:addressCountry pa-country:NO ;
    pa:coastalOrMarine 1 ;
    pa:countryName "Norway" ;
    pa:designationStatus "Designated site" ;
    pa:designationType eea-desig:NO02 ;
    pa:eeaRowId 1150571 ;
    pa:eeaSiteId 183144 ;
    pa:geometryType "polygon" ;
    pa:identifierNamespace "http://www.miljodirektoratet.no/naturbase" ;
    pa:iucnCategory pa-iucn:V ;
    pa:iucnCategoryLabel "Protected Landscape/ Seascape" ;
    pa:legalFoundationYear "2003"^^xsd:gYear ;
    pa:majorEcosystemType "Marine and terrestrial" ;
    pa:marineAreaPercent 8.69e+00 ;
    pa:nationalSiteId "VV00002196" ;
    pa:protectedSiteLocalId "VV00002196" ;
    pa:protectedSiteNamespace "http://www.miljodirektoratet.no/naturbase" ;
    pa:regionCode "NO" ;
    pa:reportingDataset "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite" ;
    pa:reportingDate "2026-04-07" ;
    pa:reportingFlag "A" ;
    pa:reportingStatus "valid" ;
    pa:shapeAreaSquareDegrees 1.12638e-02 ;
    pa:shapeLengthDegrees 7.076905e-01 ;
    pa:siteAreaHectares 5.1327e+03 ;
    pa:siteName "Møysalen" ;
    pa:spatialDataAccess "public" ;
    pa:spatialResolution "Scale larger 100K" .

<file:///github/workspace/555560034> a geojson:Feature ;
    dcterms:identifier "VV00003080" ;
    geojson:geometry [ a geojson:MultiPolygon ;
            geojson:coordinates ( ( ( ( 1.045751e+01 6.35445e+01 ) ( 1.070522e+01 6.35445e+01 ) ( 1.070522e+01 6.361017e+01 ) ( 1.045751e+01 6.361017e+01 ) ( 1.045751e+01 6.35445e+01 ) ) ) ) ] ;
    schema:addressCountry pa-country:NO ;
    pa:coastalOrMarine 1 ;
    pa:countryName "Norway" ;
    pa:designationStatus "Designated site" ;
    pa:designationType eea-desig:NO05 ;
    pa:eeaRowId 1147327 ;
    pa:eeaSiteId 555560034 ;
    pa:geometryType "polygon" ;
    pa:identifierNamespace "http://www.miljodirektoratet.no/naturbase" ;
    pa:iucnCategory pa-iucn:notReported ;
    pa:iucnCategoryLabel "Not reported" ;
    pa:legalFoundationYear "2013"^^xsd:gYear ;
    pa:majorEcosystemType "Marine" ;
    pa:marineAreaPercent 1e+02 ;
    pa:nationalSiteId "VV00003080" ;
    pa:protectedSiteLocalId "VV00003080" ;
    pa:protectedSiteNamespace "http://www.miljodirektoratet.no/naturbase" ;
    pa:regionCode "NO" ;
    pa:reportingDataset "https://reportnet.europa.eu/dataflow/1752/dataCollection/99142?countryCode=NO&snapshotId=104962&tableName=ProtectedSite" ;
    pa:reportingDate "2026-04-07" ;
    pa:reportingFlag "A" ;
    pa:reportingStatus "valid" ;
    pa:shapeAreaSquareDegrees 7.90442e-03 ;
    pa:shapeLengthDegrees 6.034936e-01 ;
    pa:siteAreaHectares 4.37756e+03 ;
    pa:siteName "Tauterryggen" ;
    pa:spatialDataAccess "public" ;
    pa:spatialResolution "Scale larger 100K" .

[] a geojson:FeatureCollection ;
    geojson:features <file:///github/workspace/183144>,
        <file:///github/workspace/555560034> .


```


### Møysalen as served by the Seadots live EMODnet view
Feature `183154` of the Seadots OGC API - Features collection `no-naturvernomrader-emodnet-nda`, retrieved 2026-12-03: the source feature (example `live-proxy-vv00002196-moysalen` of `protected-area.source-norway-naturvernomrade`) transformed on request by `to-emodnet-nationally-designated-area`. Attributes are computed from the live source; `shape_leng` and `shape_area` from the true boundary. The foreign member `seadotsTransformReport` lists what the transform reported for this site; it is not part of the EMODnet attribute set. The dataset is described by the record `no-naturvernomrader-emodnet-nda`. Links point to the test instance (http://localhost:5000); re-export from the deployed instance to update them.
#### json
```json
{
  "type": "Feature",
  "id": 183154,
  "geometry": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            15.406614049935218,
            68.47704099010382
          ],
          [
            15.40836997176842,
            68.47640629489426
          ],
          [
            15.409192814121573,
            68.47597386830789
          ],
          [
            15.410577821328728,
            68.47559378648567
          ],
          [
            15.412088886879618,
            68.47541931115006
          ],
          [
            15.41336031332526,
            68.47549726188046
          ],
          [
            15.414755002407482,
            68.47563723261797
          ],
          [
            15.416223223418836,
            68.47577718870168
          ],
          [
            15.417640879468669,
            68.47583635767451
          ],
          [
            15.41920467082942,
            68.4758863598773
          ],
          [
            15.420474972423015,
            68.47590102824834
          ],
          [
            15.421866799397533,
            68.47587071581947
          ],
          [
            15.423111338744416,
            68.47581376682217
          ],
          [
            15.424574157670351,
            68.47567553525079
          ],
          [
            15.426017407732052,
            68.47523840417334
          ],
          [
            15.433767833442655,
            68.48313618442432
          ],
          [
            15.4588809084149,
            68.49047427306768
          ],
          [
            15.490667190082378,
            68.49423331036829
          ],
          [
            15.533099303740764,
            68.49290957033466
          ],
          [
            15.565740247816434,
            68.50522464686745
          ],
          [
            15.61448532217179,
            68.5017629871338
          ],
          [
            15.614631163634503,
            68.5017848761319
          ],
          [
            15.66260522845771,
            68.49805702308205
          ],
          [
            15.6626232527128,
            68.49807139237706
          ],
          [
            15.662665333560179,
            68.49808907500291
          ],
          [
            15.662719695121236,
            68.49810868236058
          ],
          [
            15.662771554336965,
            68.49812632635255
          ],
          [
            15.66281111453931,
            68.49814141782078
          ],
          [
            15.662885451242415,
            68.49817520731074
          ],
          [
            15.663009076897525,
            68.49822234561292
          ],
          [
            15.663157308993188,
            68.49826651646028
          ],
          [
            15.663292892644538,
            68.49830454839696
          ],
          [
            15.663364233001325,
            68.49831951415045
          ],
          [
            15.66355625340725,
            68.49836449820492
          ],
          [
            15.663733817855736,
            68.49841671458373
          ],
          [
            15.663899347290226,
            68.49847534652737
          ],
          [
            15.66398864425502,
            68.49851894251086
          ],
          [
            15.664055594796968,
            68.49855087717172
          ],
          [
            15.6641241709146,
            68.49856325246681
          ],
          [
            15.664195464415325,
            68.49856826221801
          ],
          [
            15.664256711340053,
            68.49857250446681
          ],
          [
            15.66438157337425,
            68.4985783784491
          ],
          [
            15.664467160890258,
            68.498578936588
          ],
          [
            15.664640698743199,
            68.4985772629195
          ],
          [
            15.664753176901716,
            68.49857771443372
          ],
          [
            15.664775151944108,
            68.49857673048233
          ],
          [
            15.664831377826097,
            68.49857650779485
          ],
          [
            15.664838711636719,
            68.49857647874727
          ],
          [
            15.664950813345088,
            68.49857244700766
          ],
          [
            15.665224109747294,
            68.49855441229492
          ],
          [
            15.665460658887843,
            68.49852558036936
          ],
          [
            15.665703869937115,
            68.49849053292165
          ],
          [
            15.665976957103739,
            68.4984571604304
          ],
          [
            15.666040060458087,
            68.49844973466865
          ],
          [
            15.666303734858086,
            68.49843711790567
          ],
          [
            15.666677383580334,
            68.49842298766295
          ],
          [
            15.666934014793965,
            68.49842026403184
          ],
          [
            15.667127081432008,
            68.49841761327032
          ],
          [
            15.667303276998094,
            68.49842319135607
          ],
          [
            15.667523636850943,
            68.49843406485904
          ],
          [
            15.667793678684854,
            68.49847146872666
          ],
          [
            15.66802442491074,
            68.49850283978742
          ],
          [
            15.668238213059931,
            68.49854773188892
          ],
          [
            15.668543445575207,
            68.4986093010711
          ],
          [
            15.66870079735619,
            68.4986472419745
          ],
          [
            15.668868175235161,
            68.49868523247275
          ],
          [
            15.669010995954496,
            68.49871955360682
          ],
          [
            15.669135937057352,
            68.49872802482095
          ],
          [
            15.669254187392806,
            68.49874997646484
          ],
          [
            15.669372190853318,
            68.49878009101039
          ],
          [
            15.669485703991327,
            68.49881542553726
          ],
          [
            15.669558014863371,
            68.49885469142102
          ],
          [
            15.669634992061814,
            68.49889465619732
          ],
          [
            15.669687555037628,
            68.49893579465235
          ],
          [
            15.669779652639034,
            68.49899094673073
          ],
          [
            15.669871963639382,
            68.49906152498527
          ],
          [
            15.669972194120335,
            68.49914355219722
          ],
          [
            15.670059866527927,
            68.49920607655727
          ],
          [
            15.67011991429576,
            68.49926045946441
          ],
          [
            15.670200410504911,
            68.49932830424775
          ],
          [
            15.670283080808252,
            68.4993952433891
          ],
          [
            15.670397314803854,
            68.49946295335837
          ],
          [
            15.670467288446227,
            68.4995057261943
          ],
          [
            15.670499778495158,
            68.49954595796032
          ],
          [
            15.670505234474884,
            68.49955678893679
          ],
          [
            15.670515356701035,
            68.49956831881245
          ],
          [
            15.670525854286966,
            68.4995924938042
          ],
          [
            15.670544036991762,
            68.4996202257887
          ],
          [
            15.670572018153354,
            68.49966504986041
          ],
          [
            15.670590038571941,
            68.49968731125735
          ],
          [
            15.67063856769256,
            68.49975716707748
          ],
          [
            15.670667081251343,
            68.49981167577653
          ],
          [
            15.670687786761079,
            68.4998502504362
          ],
          [
            15.670713693886459,
            68.49990755000297
          ],
          [
            15.670735357705643,
            68.49997015836732
          ],
          [
            15.670731983920698,
            68.50002945846542
          ],
          [
            15.670709719874491,
            68.50010309511823
          ],
          [
            15.670686630225003,
            68.50014893044998
          ],
          [
            15.670668054592968,
            68.50018210112782
          ],
          [
            15.67064480502212,
            68.50022255555334
          ],
          [
            15.67061913721031,
            68.50026391655906
          ],
          [
            15.670600963415062,
            68.50031062916122
          ],
          [
            15.670601123162102,
            68.50031601006138
          ],
          [
            15.670615077736446,
            68.50037425431272
          ],
          [
            15.670621226233932,
            68.50040840251795
          ],
          [
            15.670644340225811,
            68.50045396355978
          ],
          [
            15.670663295963429,
            68.50050770321137
          ],
          [
            15.670704489970278,
            68.50057749862518
          ],
          [
            15.670723036880753,
            68.5006339306726
          ],
          [
            15.670717033888625,
            68.50067880080957
          ],
          [
            15.670715547724443,
            68.50071109597665
          ],
          [
            15.670723547967173,
            68.5007334870873
          ],
          [
            15.670727404196544,
            68.50078100859997
          ],
          [
            15.67073646969828,
            68.50083927237448
          ],
          [
            15.67074250932245,
            68.50086974362509
          ],
          [
            15.670743627821489,
            68.50090740992263
          ],
          [
            15.670741369384867,
            68.50091369740757
          ],
          [
            15.670729222859848,
            68.50092459870841
          ],
          [
            15.670681414872082,
            68.50096147387114
          ],
          [
            15.670655351717793,
            68.50098131030384
          ],
          [
            15.670604510668058,
            68.50100662725447
          ],
          [
            15.67053682654896,
            68.50103290839064
          ],
          [
            15.670483843008801,
            68.50105195540088
          ],
          [
            15.670401489384423,
            68.50107829507164
          ],
          [
            15.670289845332984,
            68.5011146178097
          ],
          [
            15.670193228788865,
            68.50114648555605
          ],
          [
            15.670084164355437,
            68.50117912047226
          ],
          [
            15.669941453957339,
            68.50123978389558
          ],
          [
            15.669732099087529,
            68.50135363153609
          ],
          [
            15.66952856759937,
            68.50149077567406
          ],
          [
            15.66939900860441,
            68.50158277846684
          ],
          [
            15.669248698380597,
            68.50170894694716
          ],
          [
            15.669139026179439,
            68.501795488711
          ],
          [
            15.668976225309098,
            68.50191282718629
          ],
          [
            15.668864151088123,
            68.50200915479033
          ],
          [
            15.668699622037968,
            68.50214255478465
          ],
          [
            15.668548959099768,
            68.50225706401582
          ],
          [
            15.668365787277914,
            68.50235555792838
          ],
          [
            15.66820508152538,
            68.50245306529239
          ],
          [
            15.667993476486615,
            68.50257418470926
          ],
          [
            15.667851765208807,
            68.50266085307285
          ],
          [
            15.66765918126673,
            68.5027637785506
          ],
          [
            15.667553722029309,
            68.50283604140954
          ],
          [
            15.667429128920753,
            68.50291456903302
          ],
          [
            15.667339154880489,
            68.50301439539571
          ],
          [
            15.66726260190876,
            68.50308017500828
          ],
          [
            15.66715445640732,
            68.5031443759805
          ],
          [
            15.667031554911354,
            68.50320576535799
          ],
          [
            15.666990546987124,
            68.50322485334436
          ],
          [
            15.666952166838227,
            68.50325011964469
          ],
          [
            15.666839450712555,
            68.5033169396391
          ],
          [
            15.666699354792225,
            68.50337579598711
          ],
          [
            15.666565711123075,
            68.50341301077306
          ],
          [
            15.666417517426805,
            68.50343781598949
          ],
          [
            15.666295495351703,
            68.50345453460024
          ],
          [
            15.666210442216476,
            68.50347272088393
          ],
          [
            15.666152528787093,
            68.50349905112226
          ],
          [
            15.666140882401974,
            68.50351873992791
          ],
          [
            15.666115281973159,
            68.5035627906875
          ],
          [
            15.666087712393592,
            68.50362299385303
          ],
          [
            15.666074425977603,
            68.50366170390863
          ],
          [
            15.666043822667218,
            68.50371025911436
          ],
          [
            15.665994322926936,
            68.5037731503363
          ],
          [
            15.665939432771756,
            68.5038191110969
          ],
          [
            15.665884674603877,
            68.50386955592526
          ],
          [
            15.66585867930827,
            68.50390024406857
          ],
          [
            15.665851475974497,
            68.50390475724764
          ],
          [
            15.665808517658823,
            68.50394071480562
          ],
          [
            15.665739214664853,
            68.50399552249034
          ],
          [
            15.665231902225296,
            68.50512882097634
          ],
          [
            15.664939603535714,
            68.5059909340394
          ],
          [
            15.664300185661459,
            68.50670203315043
          ],
          [
            15.664360524756429,
            68.50792160762816
          ],
          [
            15.664774846210324,
            68.50909251318573
          ],
          [
            15.665423747652223,
            68.50997125797855
          ],
          [
            15.666528794696523,
            68.5109534890721
          ],
          [
            15.6675659974569,
            68.51135890354237
          ],
          [
            15.665191568185968,
            68.51206200423776
          ],
          [
            15.662327292493226,
            68.51281767936273
          ],
          [
            15.659312930382736,
            68.51347541235485
          ],
          [
            15.657469992529633,
            68.51403854796848
          ],
          [
            15.656898024843269,
            68.51456108917964
          ],
          [
            15.655642584484687,
            68.51513105399226
          ],
          [
            15.655366218167762,
            68.51573306860128
          ],
          [
            15.65498257435674,
            68.51683777580809
          ],
          [
            15.654174618814231,
            68.51850919381337
          ],
          [
            15.653567538502399,
            68.51950731616454
          ],
          [
            15.652695927250614,
            68.52068557863527
          ],
          [
            15.652524804152815,
            68.52153831593164
          ],
          [
            15.65278499891157,
            68.52291855940209
          ],
          [
            15.653198301360232,
            68.52451346754923
          ],
          [
            15.653249782135939,
            68.52544606226522
          ],
          [
            15.652186340321085,
            68.52590762151796
          ],
          [
            15.650263812040299,
            68.52637501203307
          ],
          [
            15.631593271210404,
            68.52833432402002
          ],
          [
            15.629972522595134,
            68.52897919050847
          ],
          [
            15.628429599259533,
            68.5298460054133
          ],
          [
            15.627451118424027,
            68.53076451412463
          ],
          [
            15.627528527538152,
            68.53178670725633
          ],
          [
            15.62841388816931,
            68.5327969121464
          ],
          [
            15.628491098341177,
            68.53381013635165
          ],
          [
            15.628962084876386,
            68.53489364051057
          ],
          [
            15.629901118575255,
            68.53607396090389
          ],
          [
            15.629726263740915,
            68.53682802373221
          ],
          [
            15.627364441182953,
            68.5373302471584
          ],
          [
            15.626030534928999,
            68.5378015253551
          ],
          [
            15.62600820501042,
            68.53876139536813
          ],
          [
            15.625664749576472,
            68.53962362086608
          ],
          [
            15.624879176247711,
            68.5404338539748
          ],
          [
            15.624036369264568,
            68.54095719385127
          ],
          [
            15.623722937077194,
            68.5411467086093
          ],
          [
            15.62229100749469,
            68.54162737840905
          ],
          [
            15.621783335559677,
            68.5418714230244
          ],
          [
            15.620833533245516,
            68.54206328451276
          ],
          [
            15.618592199483045,
            68.54251103269344
          ],
          [
            15.616266322805352,
            68.5431401470262
          ],
          [
            15.614820105293683,
            68.54343074906083
          ],
          [
            15.611244088727286,
            68.54345275626788
          ],
          [
            15.609339064864573,
            68.54276008057836
          ],
          [
            15.607358264436055,
            68.54196899720095
          ],
          [
            15.603209998611021,
            68.54166104374153
          ],
          [
            15.60033775912842,
            68.54049637240624
          ],
          [
            15.598310864870678,
            68.53980400844604
          ],
          [
            15.597391386985436,
            68.53930500889389
          ],
          [
            15.596851917722212,
            68.538356200846
          ],
          [
            15.596347238023178,
            68.53686912184223
          ],
          [
            15.595896812063387,
            68.53557916910036
          ],
          [
            15.595145402947933,
            68.53495399439805
          ],
          [
            15.593982294235303,
            68.53448274647577
          ],
          [
            15.589023835069703,
            68.53403380309706
          ],
          [
            15.587779292903386,
            68.53404838465624
          ],
          [
            15.581507640767528,
            68.53565216644165
          ],
          [
            15.568942118090465,
            68.5380168097037
          ],
          [
            15.568228462910554,
            68.54001941415117
          ],
          [
            15.56285377605568,
            68.5437046711894
          ],
          [
            15.555783665268615,
            68.54566604102519
          ],
          [
            15.545873689407136,
            68.5461053386519
          ],
          [
            15.453252357280844,
            68.54724375640829
          ],
          [
            15.453196996969243,
            68.54724435405682
          ],
          [
            15.44158033735614,
            68.54736979144863
          ],
          [
            15.429995043750294,
            68.5447537139481
          ],
          [
            15.423890341640965,
            68.5378381247924
          ],
          [
            15.423058805368816,
            68.53501491956293
          ],
          [
            15.421031913389799,
            68.53297957894571
          ],
          [
            15.419311405287468,
            68.53183845892063
          ],
          [
            15.410151479461435,
            68.5304709698256
          ],
          [
            15.409665690285639,
            68.53038721904986
          ],
          [
            15.408280598933905,
            68.52963729040633
          ],
          [
            15.405732874578808,
            68.52814556212539
          ],
          [
            15.403558571310267,
            68.52703865230126
          ],
          [
            15.40364701310342,
            68.52650918416221
          ],
          [
            15.40520775426094,
            68.52481927116271
          ],
          [
            15.405322320188334,
            68.52437054886728
          ],
          [
            15.40516387536818,
            68.52372525847088
          ],
          [
            15.40502016838111,
            68.52255067633497
          ],
          [
            15.405758833782444,
            68.52143674762847
          ],
          [
            15.407526570913976,
            68.52038310468336
          ],
          [
            15.40907375297421,
            68.51934791774187
          ],
          [
            15.41136081230499,
            68.51862481852089
          ],
          [
            15.41442880394166,
            68.51778316681914
          ],
          [
            15.417014771828162,
            68.51736419592397
          ],
          [
            15.42062180493188,
            68.51664907785855
          ],
          [
            15.420668302187076,
            68.51468036841713
          ],
          [
            15.424276080305896,
            68.51372139266003
          ],
          [
            15.423656657643194,
            68.51239286142889
          ],
          [
            15.422824485852837,
            68.51196525632052
          ],
          [
            15.422789666213399,
            68.51075911015857
          ],
          [
            15.423186279228688,
            68.50985063287979
          ],
          [
            15.423375898701803,
            68.50952727271739
          ],
          [
            15.424604147966834,
            68.50849265241645
          ],
          [
            15.425571567275572,
            68.50792533871886
          ],
          [
            15.426049955073033,
            68.50734114354901
          ],
          [
            15.426013917563933,
            68.50674031497078
          ],
          [
            15.425999536435807,
            68.50597799018625
          ],
          [
            15.426866185269667,
            68.50524930357422
          ],
          [
            15.428282961613096,
            68.5038734447523
          ],
          [
            15.427869629936197,
            68.50270853369419
          ],
          [
            15.426957032197958,
            68.50228034691413
          ],
          [
            15.426505658179323,
            68.50169833237692
          ],
          [
            15.423704093289698,
            68.50093427538727
          ],
          [
            15.4209739004046,
            68.50008012404558
          ],
          [
            15.419938554008668,
            68.49962530039207
          ],
          [
            15.418491703021086,
            68.49937769315449
          ],
          [
            15.417315308499957,
            68.49923711852296
          ],
          [
            15.415845638431417,
            68.49908838319678
          ],
          [
            15.41444973872561,
            68.49897505966757
          ],
          [
            15.412711346908859,
            68.49880911201436
          ],
          [
            15.411531748697387,
            68.49848903611854
          ],
          [
            15.410620040279417,
            68.49809672464049
          ],
          [
            15.409901000189098,
            68.49754231735415
          ],
          [
            15.409230482441265,
            68.49697899915606
          ],
          [
            15.40873411439396,
            68.49654072995861
          ],
          [
            15.408138365140475,
            68.4960399183342
          ],
          [
            15.407517792350063,
            68.4955301959407
          ],
          [
            15.406824325456238,
            68.49502970662651
          ],
          [
            15.4063014978705,
            68.49450153585848
          ],
          [
            15.405964881222813,
            68.49411910708517
          ],
          [
            15.405852595661585,
            68.49399157107912
          ],
          [
            15.405574471949537,
            68.49348989237453
          ],
          [
            15.406371685773028,
            68.49296758521662
          ],
          [
            15.407638983950134,
            68.49274952591945
          ],
          [
            15.40934772473691,
            68.49262877027459
          ],
          [
            15.410616681385207,
            68.49251804276876
          ],
          [
            15.412154306124604,
            68.49239767706831
          ],
          [
            15.413449072668964,
            68.49237655430446
          ],
          [
            15.414940921065213,
            68.49242668606519
          ],
          [
            15.416287038672131,
            68.49251304198366
          ],
          [
            15.417681722965314,
            68.49260814553189
          ],
          [
            15.420918544529366,
            68.49319900594617
          ],
          [
            15.427900844130908,
            68.49160352688169
          ],
          [
            15.428515657557245,
            68.49038594448702
          ],
          [
            15.422570179970146,
            68.48963417460263
          ],
          [
            15.418514569282141,
            68.48625317124832
          ],
          [
            15.418581223534922,
            68.48573567468434
          ],
          [
            15.418425164152064,
            68.48522492223354
          ],
          [
            15.41817113605852,
            68.48471423445696
          ],
          [
            15.417674622071601,
            68.48427608131496
          ],
          [
            15.416739694190563,
            68.48393749565088
          ],
          [
            15.415490737398523,
            68.48377924165813
          ],
          [
            15.41438731252367,
            68.48354886722763
          ],
          [
            15.413209387414753,
            68.4832646758941
          ],
          [
            15.412590686828324,
            68.48284456737107
          ],
          [
            15.412093585778752,
            68.48237940276888
          ],
          [
            15.411620935872463,
            68.4819142664057
          ],
          [
            15.411246586828641,
            68.48146664632911
          ],
          [
            15.41091932120297,
            68.48094742739761
          ],
          [
            15.410323118410782,
            68.48040160022012
          ],
          [
            15.409580549228581,
            68.47986527674932
          ],
          [
            15.40910832819831,
            68.47941807027678
          ],
          [
            15.408733503492602,
            68.47895259755373
          ],
          [
            15.408163291502715,
            68.47848759956996
          ],
          [
            15.407714578813883,
            68.47798633880143
          ],
          [
            15.406614049935218,
            68.47704099010382
          ]
        ]
      ]
    ]
  },
  "properties": {
    "natdaid": 183154,
    "countrycod": "NO",
    "country": "Norway",
    "regioncode": "NO",
    "sitename": "Møysalen",
    "legalfound": 2003,
    "localid": "VV00002196",
    "namespace": "http://www.miljodirektoratet.no/naturbase",
    "versionid": null,
    "metadata_v": "https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4",
    "metadata_b": "2026-12-03",
    "metadata_s": null,
    "metadata_f": null,
    "metadata_1": null,
    "geomtype": "polygon",
    "id": null,
    "coast_mar": 1,
    "nationalid": "VV00002196",
    "designated": "Designated site",
    "designatio": "NO01",
    "iucncatego": "II",
    "iucndesc": "National Park",
    "iucnlink": null,
    "sitearea": 5132.7,
    "majorecosy": "Marine and terrestrial",
    "marinearea": null,
    "spatialdat": "public",
    "spatialres": "Scale larger 100K",
    "pslocalid": "VV00002196",
    "psnamespac": "http://www.miljodirektoratet.no/naturbase",
    "psversioni": null,
    "remark": null,
    "shape_leng": 0.70769048,
    "shape_area": 0.0112638
  },
  "links": [
    {
      "rel": "http://www.w3.org/ns/prov#wasDerivedFrom",
      "type": "application/geo+json",
      "title": "Source feature (source-faithful collection)",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items/28621"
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
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=json"
    },
    {
      "rel": "alternate",
      "type": "application/ld+json",
      "title": "This document as RDF (JSON-LD)",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=jsonld"
    },
    {
      "rel": "alternate",
      "type": "text/html",
      "title": "This document as HTML",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=html"
    },
    {
      "rel": "collection",
      "type": "application/json",
      "title": "Norwegian marine protected sites - EMODnet nationally designated areas view, live",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda"
    }
  ],
  "seadotsTransformReport": {
    "needsMarineAreaOverlay": [
      "VV00002196"
    ]
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/context.jsonld",
  "type": "Feature",
  "id": 183154,
  "geometry": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            15.406614049935218,
            68.47704099010382
          ],
          [
            15.40836997176842,
            68.47640629489426
          ],
          [
            15.409192814121573,
            68.47597386830789
          ],
          [
            15.410577821328728,
            68.47559378648567
          ],
          [
            15.412088886879618,
            68.47541931115006
          ],
          [
            15.41336031332526,
            68.47549726188046
          ],
          [
            15.414755002407482,
            68.47563723261797
          ],
          [
            15.416223223418836,
            68.47577718870168
          ],
          [
            15.417640879468669,
            68.47583635767451
          ],
          [
            15.41920467082942,
            68.4758863598773
          ],
          [
            15.420474972423015,
            68.47590102824834
          ],
          [
            15.421866799397533,
            68.47587071581947
          ],
          [
            15.423111338744416,
            68.47581376682217
          ],
          [
            15.424574157670351,
            68.47567553525079
          ],
          [
            15.426017407732052,
            68.47523840417334
          ],
          [
            15.433767833442655,
            68.48313618442432
          ],
          [
            15.4588809084149,
            68.49047427306768
          ],
          [
            15.490667190082378,
            68.49423331036829
          ],
          [
            15.533099303740764,
            68.49290957033466
          ],
          [
            15.565740247816434,
            68.50522464686745
          ],
          [
            15.61448532217179,
            68.5017629871338
          ],
          [
            15.614631163634503,
            68.5017848761319
          ],
          [
            15.66260522845771,
            68.49805702308205
          ],
          [
            15.6626232527128,
            68.49807139237706
          ],
          [
            15.662665333560179,
            68.49808907500291
          ],
          [
            15.662719695121236,
            68.49810868236058
          ],
          [
            15.662771554336965,
            68.49812632635255
          ],
          [
            15.66281111453931,
            68.49814141782078
          ],
          [
            15.662885451242415,
            68.49817520731074
          ],
          [
            15.663009076897525,
            68.49822234561292
          ],
          [
            15.663157308993188,
            68.49826651646028
          ],
          [
            15.663292892644538,
            68.49830454839696
          ],
          [
            15.663364233001325,
            68.49831951415045
          ],
          [
            15.66355625340725,
            68.49836449820492
          ],
          [
            15.663733817855736,
            68.49841671458373
          ],
          [
            15.663899347290226,
            68.49847534652737
          ],
          [
            15.66398864425502,
            68.49851894251086
          ],
          [
            15.664055594796968,
            68.49855087717172
          ],
          [
            15.6641241709146,
            68.49856325246681
          ],
          [
            15.664195464415325,
            68.49856826221801
          ],
          [
            15.664256711340053,
            68.49857250446681
          ],
          [
            15.66438157337425,
            68.4985783784491
          ],
          [
            15.664467160890258,
            68.498578936588
          ],
          [
            15.664640698743199,
            68.4985772629195
          ],
          [
            15.664753176901716,
            68.49857771443372
          ],
          [
            15.664775151944108,
            68.49857673048233
          ],
          [
            15.664831377826097,
            68.49857650779485
          ],
          [
            15.664838711636719,
            68.49857647874727
          ],
          [
            15.664950813345088,
            68.49857244700766
          ],
          [
            15.665224109747294,
            68.49855441229492
          ],
          [
            15.665460658887843,
            68.49852558036936
          ],
          [
            15.665703869937115,
            68.49849053292165
          ],
          [
            15.665976957103739,
            68.4984571604304
          ],
          [
            15.666040060458087,
            68.49844973466865
          ],
          [
            15.666303734858086,
            68.49843711790567
          ],
          [
            15.666677383580334,
            68.49842298766295
          ],
          [
            15.666934014793965,
            68.49842026403184
          ],
          [
            15.667127081432008,
            68.49841761327032
          ],
          [
            15.667303276998094,
            68.49842319135607
          ],
          [
            15.667523636850943,
            68.49843406485904
          ],
          [
            15.667793678684854,
            68.49847146872666
          ],
          [
            15.66802442491074,
            68.49850283978742
          ],
          [
            15.668238213059931,
            68.49854773188892
          ],
          [
            15.668543445575207,
            68.4986093010711
          ],
          [
            15.66870079735619,
            68.4986472419745
          ],
          [
            15.668868175235161,
            68.49868523247275
          ],
          [
            15.669010995954496,
            68.49871955360682
          ],
          [
            15.669135937057352,
            68.49872802482095
          ],
          [
            15.669254187392806,
            68.49874997646484
          ],
          [
            15.669372190853318,
            68.49878009101039
          ],
          [
            15.669485703991327,
            68.49881542553726
          ],
          [
            15.669558014863371,
            68.49885469142102
          ],
          [
            15.669634992061814,
            68.49889465619732
          ],
          [
            15.669687555037628,
            68.49893579465235
          ],
          [
            15.669779652639034,
            68.49899094673073
          ],
          [
            15.669871963639382,
            68.49906152498527
          ],
          [
            15.669972194120335,
            68.49914355219722
          ],
          [
            15.670059866527927,
            68.49920607655727
          ],
          [
            15.67011991429576,
            68.49926045946441
          ],
          [
            15.670200410504911,
            68.49932830424775
          ],
          [
            15.670283080808252,
            68.4993952433891
          ],
          [
            15.670397314803854,
            68.49946295335837
          ],
          [
            15.670467288446227,
            68.4995057261943
          ],
          [
            15.670499778495158,
            68.49954595796032
          ],
          [
            15.670505234474884,
            68.49955678893679
          ],
          [
            15.670515356701035,
            68.49956831881245
          ],
          [
            15.670525854286966,
            68.4995924938042
          ],
          [
            15.670544036991762,
            68.4996202257887
          ],
          [
            15.670572018153354,
            68.49966504986041
          ],
          [
            15.670590038571941,
            68.49968731125735
          ],
          [
            15.67063856769256,
            68.49975716707748
          ],
          [
            15.670667081251343,
            68.49981167577653
          ],
          [
            15.670687786761079,
            68.4998502504362
          ],
          [
            15.670713693886459,
            68.49990755000297
          ],
          [
            15.670735357705643,
            68.49997015836732
          ],
          [
            15.670731983920698,
            68.50002945846542
          ],
          [
            15.670709719874491,
            68.50010309511823
          ],
          [
            15.670686630225003,
            68.50014893044998
          ],
          [
            15.670668054592968,
            68.50018210112782
          ],
          [
            15.67064480502212,
            68.50022255555334
          ],
          [
            15.67061913721031,
            68.50026391655906
          ],
          [
            15.670600963415062,
            68.50031062916122
          ],
          [
            15.670601123162102,
            68.50031601006138
          ],
          [
            15.670615077736446,
            68.50037425431272
          ],
          [
            15.670621226233932,
            68.50040840251795
          ],
          [
            15.670644340225811,
            68.50045396355978
          ],
          [
            15.670663295963429,
            68.50050770321137
          ],
          [
            15.670704489970278,
            68.50057749862518
          ],
          [
            15.670723036880753,
            68.5006339306726
          ],
          [
            15.670717033888625,
            68.50067880080957
          ],
          [
            15.670715547724443,
            68.50071109597665
          ],
          [
            15.670723547967173,
            68.5007334870873
          ],
          [
            15.670727404196544,
            68.50078100859997
          ],
          [
            15.67073646969828,
            68.50083927237448
          ],
          [
            15.67074250932245,
            68.50086974362509
          ],
          [
            15.670743627821489,
            68.50090740992263
          ],
          [
            15.670741369384867,
            68.50091369740757
          ],
          [
            15.670729222859848,
            68.50092459870841
          ],
          [
            15.670681414872082,
            68.50096147387114
          ],
          [
            15.670655351717793,
            68.50098131030384
          ],
          [
            15.670604510668058,
            68.50100662725447
          ],
          [
            15.67053682654896,
            68.50103290839064
          ],
          [
            15.670483843008801,
            68.50105195540088
          ],
          [
            15.670401489384423,
            68.50107829507164
          ],
          [
            15.670289845332984,
            68.5011146178097
          ],
          [
            15.670193228788865,
            68.50114648555605
          ],
          [
            15.670084164355437,
            68.50117912047226
          ],
          [
            15.669941453957339,
            68.50123978389558
          ],
          [
            15.669732099087529,
            68.50135363153609
          ],
          [
            15.66952856759937,
            68.50149077567406
          ],
          [
            15.66939900860441,
            68.50158277846684
          ],
          [
            15.669248698380597,
            68.50170894694716
          ],
          [
            15.669139026179439,
            68.501795488711
          ],
          [
            15.668976225309098,
            68.50191282718629
          ],
          [
            15.668864151088123,
            68.50200915479033
          ],
          [
            15.668699622037968,
            68.50214255478465
          ],
          [
            15.668548959099768,
            68.50225706401582
          ],
          [
            15.668365787277914,
            68.50235555792838
          ],
          [
            15.66820508152538,
            68.50245306529239
          ],
          [
            15.667993476486615,
            68.50257418470926
          ],
          [
            15.667851765208807,
            68.50266085307285
          ],
          [
            15.66765918126673,
            68.5027637785506
          ],
          [
            15.667553722029309,
            68.50283604140954
          ],
          [
            15.667429128920753,
            68.50291456903302
          ],
          [
            15.667339154880489,
            68.50301439539571
          ],
          [
            15.66726260190876,
            68.50308017500828
          ],
          [
            15.66715445640732,
            68.5031443759805
          ],
          [
            15.667031554911354,
            68.50320576535799
          ],
          [
            15.666990546987124,
            68.50322485334436
          ],
          [
            15.666952166838227,
            68.50325011964469
          ],
          [
            15.666839450712555,
            68.5033169396391
          ],
          [
            15.666699354792225,
            68.50337579598711
          ],
          [
            15.666565711123075,
            68.50341301077306
          ],
          [
            15.666417517426805,
            68.50343781598949
          ],
          [
            15.666295495351703,
            68.50345453460024
          ],
          [
            15.666210442216476,
            68.50347272088393
          ],
          [
            15.666152528787093,
            68.50349905112226
          ],
          [
            15.666140882401974,
            68.50351873992791
          ],
          [
            15.666115281973159,
            68.5035627906875
          ],
          [
            15.666087712393592,
            68.50362299385303
          ],
          [
            15.666074425977603,
            68.50366170390863
          ],
          [
            15.666043822667218,
            68.50371025911436
          ],
          [
            15.665994322926936,
            68.5037731503363
          ],
          [
            15.665939432771756,
            68.5038191110969
          ],
          [
            15.665884674603877,
            68.50386955592526
          ],
          [
            15.66585867930827,
            68.50390024406857
          ],
          [
            15.665851475974497,
            68.50390475724764
          ],
          [
            15.665808517658823,
            68.50394071480562
          ],
          [
            15.665739214664853,
            68.50399552249034
          ],
          [
            15.665231902225296,
            68.50512882097634
          ],
          [
            15.664939603535714,
            68.5059909340394
          ],
          [
            15.664300185661459,
            68.50670203315043
          ],
          [
            15.664360524756429,
            68.50792160762816
          ],
          [
            15.664774846210324,
            68.50909251318573
          ],
          [
            15.665423747652223,
            68.50997125797855
          ],
          [
            15.666528794696523,
            68.5109534890721
          ],
          [
            15.6675659974569,
            68.51135890354237
          ],
          [
            15.665191568185968,
            68.51206200423776
          ],
          [
            15.662327292493226,
            68.51281767936273
          ],
          [
            15.659312930382736,
            68.51347541235485
          ],
          [
            15.657469992529633,
            68.51403854796848
          ],
          [
            15.656898024843269,
            68.51456108917964
          ],
          [
            15.655642584484687,
            68.51513105399226
          ],
          [
            15.655366218167762,
            68.51573306860128
          ],
          [
            15.65498257435674,
            68.51683777580809
          ],
          [
            15.654174618814231,
            68.51850919381337
          ],
          [
            15.653567538502399,
            68.51950731616454
          ],
          [
            15.652695927250614,
            68.52068557863527
          ],
          [
            15.652524804152815,
            68.52153831593164
          ],
          [
            15.65278499891157,
            68.52291855940209
          ],
          [
            15.653198301360232,
            68.52451346754923
          ],
          [
            15.653249782135939,
            68.52544606226522
          ],
          [
            15.652186340321085,
            68.52590762151796
          ],
          [
            15.650263812040299,
            68.52637501203307
          ],
          [
            15.631593271210404,
            68.52833432402002
          ],
          [
            15.629972522595134,
            68.52897919050847
          ],
          [
            15.628429599259533,
            68.5298460054133
          ],
          [
            15.627451118424027,
            68.53076451412463
          ],
          [
            15.627528527538152,
            68.53178670725633
          ],
          [
            15.62841388816931,
            68.5327969121464
          ],
          [
            15.628491098341177,
            68.53381013635165
          ],
          [
            15.628962084876386,
            68.53489364051057
          ],
          [
            15.629901118575255,
            68.53607396090389
          ],
          [
            15.629726263740915,
            68.53682802373221
          ],
          [
            15.627364441182953,
            68.5373302471584
          ],
          [
            15.626030534928999,
            68.5378015253551
          ],
          [
            15.62600820501042,
            68.53876139536813
          ],
          [
            15.625664749576472,
            68.53962362086608
          ],
          [
            15.624879176247711,
            68.5404338539748
          ],
          [
            15.624036369264568,
            68.54095719385127
          ],
          [
            15.623722937077194,
            68.5411467086093
          ],
          [
            15.62229100749469,
            68.54162737840905
          ],
          [
            15.621783335559677,
            68.5418714230244
          ],
          [
            15.620833533245516,
            68.54206328451276
          ],
          [
            15.618592199483045,
            68.54251103269344
          ],
          [
            15.616266322805352,
            68.5431401470262
          ],
          [
            15.614820105293683,
            68.54343074906083
          ],
          [
            15.611244088727286,
            68.54345275626788
          ],
          [
            15.609339064864573,
            68.54276008057836
          ],
          [
            15.607358264436055,
            68.54196899720095
          ],
          [
            15.603209998611021,
            68.54166104374153
          ],
          [
            15.60033775912842,
            68.54049637240624
          ],
          [
            15.598310864870678,
            68.53980400844604
          ],
          [
            15.597391386985436,
            68.53930500889389
          ],
          [
            15.596851917722212,
            68.538356200846
          ],
          [
            15.596347238023178,
            68.53686912184223
          ],
          [
            15.595896812063387,
            68.53557916910036
          ],
          [
            15.595145402947933,
            68.53495399439805
          ],
          [
            15.593982294235303,
            68.53448274647577
          ],
          [
            15.589023835069703,
            68.53403380309706
          ],
          [
            15.587779292903386,
            68.53404838465624
          ],
          [
            15.581507640767528,
            68.53565216644165
          ],
          [
            15.568942118090465,
            68.5380168097037
          ],
          [
            15.568228462910554,
            68.54001941415117
          ],
          [
            15.56285377605568,
            68.5437046711894
          ],
          [
            15.555783665268615,
            68.54566604102519
          ],
          [
            15.545873689407136,
            68.5461053386519
          ],
          [
            15.453252357280844,
            68.54724375640829
          ],
          [
            15.453196996969243,
            68.54724435405682
          ],
          [
            15.44158033735614,
            68.54736979144863
          ],
          [
            15.429995043750294,
            68.5447537139481
          ],
          [
            15.423890341640965,
            68.5378381247924
          ],
          [
            15.423058805368816,
            68.53501491956293
          ],
          [
            15.421031913389799,
            68.53297957894571
          ],
          [
            15.419311405287468,
            68.53183845892063
          ],
          [
            15.410151479461435,
            68.5304709698256
          ],
          [
            15.409665690285639,
            68.53038721904986
          ],
          [
            15.408280598933905,
            68.52963729040633
          ],
          [
            15.405732874578808,
            68.52814556212539
          ],
          [
            15.403558571310267,
            68.52703865230126
          ],
          [
            15.40364701310342,
            68.52650918416221
          ],
          [
            15.40520775426094,
            68.52481927116271
          ],
          [
            15.405322320188334,
            68.52437054886728
          ],
          [
            15.40516387536818,
            68.52372525847088
          ],
          [
            15.40502016838111,
            68.52255067633497
          ],
          [
            15.405758833782444,
            68.52143674762847
          ],
          [
            15.407526570913976,
            68.52038310468336
          ],
          [
            15.40907375297421,
            68.51934791774187
          ],
          [
            15.41136081230499,
            68.51862481852089
          ],
          [
            15.41442880394166,
            68.51778316681914
          ],
          [
            15.417014771828162,
            68.51736419592397
          ],
          [
            15.42062180493188,
            68.51664907785855
          ],
          [
            15.420668302187076,
            68.51468036841713
          ],
          [
            15.424276080305896,
            68.51372139266003
          ],
          [
            15.423656657643194,
            68.51239286142889
          ],
          [
            15.422824485852837,
            68.51196525632052
          ],
          [
            15.422789666213399,
            68.51075911015857
          ],
          [
            15.423186279228688,
            68.50985063287979
          ],
          [
            15.423375898701803,
            68.50952727271739
          ],
          [
            15.424604147966834,
            68.50849265241645
          ],
          [
            15.425571567275572,
            68.50792533871886
          ],
          [
            15.426049955073033,
            68.50734114354901
          ],
          [
            15.426013917563933,
            68.50674031497078
          ],
          [
            15.425999536435807,
            68.50597799018625
          ],
          [
            15.426866185269667,
            68.50524930357422
          ],
          [
            15.428282961613096,
            68.5038734447523
          ],
          [
            15.427869629936197,
            68.50270853369419
          ],
          [
            15.426957032197958,
            68.50228034691413
          ],
          [
            15.426505658179323,
            68.50169833237692
          ],
          [
            15.423704093289698,
            68.50093427538727
          ],
          [
            15.4209739004046,
            68.50008012404558
          ],
          [
            15.419938554008668,
            68.49962530039207
          ],
          [
            15.418491703021086,
            68.49937769315449
          ],
          [
            15.417315308499957,
            68.49923711852296
          ],
          [
            15.415845638431417,
            68.49908838319678
          ],
          [
            15.41444973872561,
            68.49897505966757
          ],
          [
            15.412711346908859,
            68.49880911201436
          ],
          [
            15.411531748697387,
            68.49848903611854
          ],
          [
            15.410620040279417,
            68.49809672464049
          ],
          [
            15.409901000189098,
            68.49754231735415
          ],
          [
            15.409230482441265,
            68.49697899915606
          ],
          [
            15.40873411439396,
            68.49654072995861
          ],
          [
            15.408138365140475,
            68.4960399183342
          ],
          [
            15.407517792350063,
            68.4955301959407
          ],
          [
            15.406824325456238,
            68.49502970662651
          ],
          [
            15.4063014978705,
            68.49450153585848
          ],
          [
            15.405964881222813,
            68.49411910708517
          ],
          [
            15.405852595661585,
            68.49399157107912
          ],
          [
            15.405574471949537,
            68.49348989237453
          ],
          [
            15.406371685773028,
            68.49296758521662
          ],
          [
            15.407638983950134,
            68.49274952591945
          ],
          [
            15.40934772473691,
            68.49262877027459
          ],
          [
            15.410616681385207,
            68.49251804276876
          ],
          [
            15.412154306124604,
            68.49239767706831
          ],
          [
            15.413449072668964,
            68.49237655430446
          ],
          [
            15.414940921065213,
            68.49242668606519
          ],
          [
            15.416287038672131,
            68.49251304198366
          ],
          [
            15.417681722965314,
            68.49260814553189
          ],
          [
            15.420918544529366,
            68.49319900594617
          ],
          [
            15.427900844130908,
            68.49160352688169
          ],
          [
            15.428515657557245,
            68.49038594448702
          ],
          [
            15.422570179970146,
            68.48963417460263
          ],
          [
            15.418514569282141,
            68.48625317124832
          ],
          [
            15.418581223534922,
            68.48573567468434
          ],
          [
            15.418425164152064,
            68.48522492223354
          ],
          [
            15.41817113605852,
            68.48471423445696
          ],
          [
            15.417674622071601,
            68.48427608131496
          ],
          [
            15.416739694190563,
            68.48393749565088
          ],
          [
            15.415490737398523,
            68.48377924165813
          ],
          [
            15.41438731252367,
            68.48354886722763
          ],
          [
            15.413209387414753,
            68.4832646758941
          ],
          [
            15.412590686828324,
            68.48284456737107
          ],
          [
            15.412093585778752,
            68.48237940276888
          ],
          [
            15.411620935872463,
            68.4819142664057
          ],
          [
            15.411246586828641,
            68.48146664632911
          ],
          [
            15.41091932120297,
            68.48094742739761
          ],
          [
            15.410323118410782,
            68.48040160022012
          ],
          [
            15.409580549228581,
            68.47986527674932
          ],
          [
            15.40910832819831,
            68.47941807027678
          ],
          [
            15.408733503492602,
            68.47895259755373
          ],
          [
            15.408163291502715,
            68.47848759956996
          ],
          [
            15.407714578813883,
            68.47798633880143
          ],
          [
            15.406614049935218,
            68.47704099010382
          ]
        ]
      ]
    ]
  },
  "properties": {
    "natdaid": 183154,
    "countrycod": "NO",
    "country": "Norway",
    "regioncode": "NO",
    "sitename": "M\u00f8ysalen",
    "legalfound": 2003,
    "localid": "VV00002196",
    "namespace": "http://www.miljodirektoratet.no/naturbase",
    "versionid": null,
    "metadata_v": "https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4",
    "metadata_b": "2026-12-03",
    "metadata_s": null,
    "metadata_f": null,
    "metadata_1": null,
    "geomtype": "polygon",
    "_emodnetRowId": null,
    "coast_mar": 1,
    "nationalid": "VV00002196",
    "designated": "Designated site",
    "designatio": "NO01",
    "iucncatego": "II",
    "iucndesc": "National Park",
    "iucnlink": null,
    "sitearea": 5132.7,
    "majorecosy": "Marine and terrestrial",
    "marinearea": null,
    "spatialdat": "public",
    "spatialres": "Scale larger 100K",
    "pslocalid": "VV00002196",
    "psnamespac": "http://www.miljodirektoratet.no/naturbase",
    "psversioni": null,
    "remark": null,
    "shape_leng": 0.70769048,
    "shape_area": 0.0112638
  },
  "links": [
    {
      "rel": "http://www.w3.org/ns/prov#wasDerivedFrom",
      "type": "application/geo+json",
      "title": "Source feature (source-faithful collection)",
      "href": "http://localhost:5000/collections/no-naturvernomrader/items/28621"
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
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=json"
    },
    {
      "rel": "alternate",
      "type": "application/ld+json",
      "title": "This document as RDF (JSON-LD)",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=jsonld"
    },
    {
      "rel": "alternate",
      "type": "text/html",
      "title": "This document as HTML",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=html"
    },
    {
      "rel": "collection",
      "type": "application/json",
      "title": "Norwegian marine protected sites - EMODnet nationally designated areas view, live",
      "href": "http://localhost:5000/collections/no-naturvernomrader-emodnet-nda"
    }
  ],
  "seadotsTransformReport": {
    "needsMarineAreaOverlay": [
      "VV00002196"
    ]
  }
}
```

#### ttl
```ttl
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix eea-desig: <http://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix ns1: <http://www.iana.org/assignments/> .
@prefix oa: <http://www.w3.org/ns/oa#> .
@prefix pa: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/> .
@prefix pa-country: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/country/> .
@prefix pa-iucn: <https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/iucn/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<file:///github/workspace/183154> a geojson:Feature ;
    dcterms:identifier "VV00002196" ;
    rdfs:seeAlso [ rdfs:label "This document as JSON" ;
            dcterms:type "application/geo+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/self> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=json> ],
        [ rdfs:label "Source feature (source-faithful collection)" ;
            dcterms:type "application/geo+json" ;
            ns1:relation prov:wasDerivedFrom ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader/items/28621> ],
        [ rdfs:label "Norwegian marine protected sites - EMODnet nationally designated areas view, live" ;
            dcterms:type "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/collection> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda> ],
        [ rdfs:label "The landing page of this server as JSON" ;
            dcterms:type "application/json" ;
            ns1:relation <http://www.iana.org/assignments/relation/root> ;
            oa:hasTarget <http://localhost:5000?f=json> ],
        [ rdfs:label "This document as RDF (JSON-LD)" ;
            dcterms:type "application/ld+json" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=jsonld> ],
        [ rdfs:label "This document as HTML" ;
            dcterms:type "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/alternate> ;
            oa:hasTarget <http://localhost:5000/collections/no-naturvernomrader-emodnet-nda/items/183154?f=html> ],
        [ rdfs:label "The landing page of this server as HTML" ;
            dcterms:type "text/html" ;
            ns1:relation <http://www.iana.org/assignments/relation/root> ;
            oa:hasTarget <http://localhost:5000?f=html> ] ;
    geojson:geometry [ a geojson:MultiPolygon ;
            geojson:coordinates ( ( ( ( 1.540661e+01 6.847704e+01 ) ( 1.540837e+01 6.847641e+01 ) ( 1.540919e+01 6.847597e+01 ) ( 1.541058e+01 6.847559e+01 ) ( 1.541209e+01 6.847542e+01 ) ( 1.541336e+01 6.84755e+01 ) ( 1.541476e+01 6.847564e+01 ) ( 1.541622e+01 6.847578e+01 ) ( 1.541764e+01 6.847584e+01 ) ( 1.54192e+01 6.847589e+01 ) ( 1.542047e+01 6.84759e+01 ) ( 1.542187e+01 6.847587e+01 ) ( 1.542311e+01 6.847581e+01 ) ( 1.542457e+01 6.847568e+01 ) ( 1.542602e+01 6.847524e+01 ) ( 1.543377e+01 6.848314e+01 ) ( 1.545888e+01 6.849047e+01 ) ( 1.549067e+01 6.849423e+01 ) ( 1.55331e+01 6.849291e+01 ) ( 1.556574e+01 6.850522e+01 ) ( 1.561449e+01 6.850176e+01 ) ( 1.561463e+01 6.850178e+01 ) ( 1.566261e+01 6.849806e+01 ) ( 1.566262e+01 6.849807e+01 ) ( 1.566267e+01 6.849809e+01 ) ( 1.566272e+01 6.849811e+01 ) ( 1.566277e+01 6.849813e+01 ) ( 1.566281e+01 6.849814e+01 ) ( 1.566289e+01 6.849818e+01 ) ( 1.566301e+01 6.849822e+01 ) ( 1.566316e+01 6.849827e+01 ) ( 1.566329e+01 6.84983e+01 ) ( 1.566336e+01 6.849832e+01 ) ( 1.566356e+01 6.849836e+01 ) ( 1.566373e+01 6.849842e+01 ) ( 1.56639e+01 6.849848e+01 ) ( 1.566399e+01 6.849852e+01 ) ( 1.566406e+01 6.849855e+01 ) ( 1.566412e+01 6.849856e+01 ) ( 1.56642e+01 6.849857e+01 ) ( 1.566426e+01 6.849857e+01 ) ( 1.566438e+01 6.849858e+01 ) ( 1.566447e+01 6.849858e+01 ) ( 1.566464e+01 6.849858e+01 ) ( 1.566475e+01 6.849858e+01 ) ( 1.566478e+01 6.849858e+01 ) ( 1.566483e+01 6.849858e+01 ) ( 1.566484e+01 6.849858e+01 ) ( 1.566495e+01 6.849857e+01 ) ( 1.566522e+01 6.849855e+01 ) ( 1.566546e+01 6.849853e+01 ) ( 1.56657e+01 6.849849e+01 ) ( 1.566598e+01 6.849846e+01 ) ( 1.566604e+01 6.849845e+01 ) ( 1.56663e+01 6.849844e+01 ) ( 1.566668e+01 6.849842e+01 ) ( 1.566693e+01 6.849842e+01 ) ( 1.566713e+01 6.849842e+01 ) ( 1.56673e+01 6.849842e+01 ) ( 1.566752e+01 6.849843e+01 ) ( 1.566779e+01 6.849847e+01 ) ( 1.566802e+01 6.84985e+01 ) ( 1.566824e+01 6.849855e+01 ) ( 1.566854e+01 6.849861e+01 ) ( 1.56687e+01 6.849865e+01 ) ( 1.566887e+01 6.849869e+01 ) ( 1.566901e+01 6.849872e+01 ) ( 1.566914e+01 6.849873e+01 ) ( 1.566925e+01 6.849875e+01 ) ( 1.566937e+01 6.849878e+01 ) ( 1.566949e+01 6.849882e+01 ) ( 1.566956e+01 6.849885e+01 ) ( 1.566963e+01 6.849889e+01 ) ( 1.566969e+01 6.849894e+01 ) ( 1.566978e+01 6.849899e+01 ) ( 1.566987e+01 6.849906e+01 ) ( 1.566997e+01 6.849914e+01 ) ( 1.567006e+01 6.849921e+01 ) ( 1.567012e+01 6.849926e+01 ) ( 1.56702e+01 6.849933e+01 ) ( 1.567028e+01 6.84994e+01 ) ( 1.56704e+01 6.849946e+01 ) ( 1.567047e+01 6.849951e+01 ) ( 1.56705e+01 6.849955e+01 ) ( 1.567051e+01 6.849956e+01 ) ( 1.567052e+01 6.849957e+01 ) ( 1.567053e+01 6.849959e+01 ) ( 1.567054e+01 6.849962e+01 ) ( 1.567057e+01 6.849967e+01 ) ( 1.567059e+01 6.849969e+01 ) ( 1.567064e+01 6.849976e+01 ) ( 1.567067e+01 6.849981e+01 ) ( 1.567069e+01 6.849985e+01 ) ( 1.567071e+01 6.849991e+01 ) ( 1.567074e+01 6.849997e+01 ) ( 1.567073e+01 6.850003e+01 ) ( 1.567071e+01 6.85001e+01 ) ( 1.567069e+01 6.850015e+01 ) ( 1.567067e+01 6.850018e+01 ) ( 1.567064e+01 6.850022e+01 ) ( 1.567062e+01 6.850026e+01 ) ( 1.56706e+01 6.850031e+01 ) ( 1.56706e+01 6.850032e+01 ) ( 1.567062e+01 6.850037e+01 ) ( 1.567062e+01 6.850041e+01 ) ( 1.567064e+01 6.850045e+01 ) ( 1.567066e+01 6.850051e+01 ) ( 1.56707e+01 6.850058e+01 ) ( 1.567072e+01 6.850063e+01 ) ( 1.567072e+01 6.850068e+01 ) ( 1.567072e+01 6.850071e+01 ) ( 1.567072e+01 6.850073e+01 ) ( 1.567073e+01 6.850078e+01 ) ( 1.567074e+01 6.850084e+01 ) ( 1.567074e+01 6.850087e+01 ) ( 1.567074e+01 6.850091e+01 ) ( 1.567074e+01 6.850091e+01 ) ( 1.567073e+01 6.850092e+01 ) ( 1.567068e+01 6.850096e+01 ) ( 1.567066e+01 6.850098e+01 ) ( 1.56706e+01 6.850101e+01 ) ( 1.567054e+01 6.850103e+01 ) ( 1.567048e+01 6.850105e+01 ) ( 1.56704e+01 6.850108e+01 ) ( 1.567029e+01 6.850111e+01 ) ( 1.567019e+01 6.850115e+01 ) ( 1.567008e+01 6.850118e+01 ) ( 1.566994e+01 6.850124e+01 ) ( 1.566973e+01 6.850135e+01 ) ( 1.566953e+01 6.850149e+01 ) ( 1.56694e+01 6.850158e+01 ) ( 1.566925e+01 6.850171e+01 ) ( 1.566914e+01 6.85018e+01 ) ( 1.566898e+01 6.850191e+01 ) ( 1.566886e+01 6.850201e+01 ) ( 1.56687e+01 6.850214e+01 ) ( 1.566855e+01 6.850226e+01 ) ( 1.566837e+01 6.850236e+01 ) ( 1.566821e+01 6.850245e+01 ) ( 1.566799e+01 6.850257e+01 ) ( 1.566785e+01 6.850266e+01 ) ( 1.566766e+01 6.850276e+01 ) ( 1.566755e+01 6.850284e+01 ) ( 1.566743e+01 6.850291e+01 ) ( 1.566734e+01 6.850301e+01 ) ( 1.566726e+01 6.850308e+01 ) ( 1.566715e+01 6.850314e+01 ) ( 1.566703e+01 6.850321e+01 ) ( 1.566699e+01 6.850322e+01 ) ( 1.566695e+01 6.850325e+01 ) ( 1.566684e+01 6.850332e+01 ) ( 1.56667e+01 6.850338e+01 ) ( 1.566657e+01 6.850341e+01 ) ( 1.566642e+01 6.850344e+01 ) ( 1.56663e+01 6.850345e+01 ) ( 1.566621e+01 6.850347e+01 ) ( 1.566615e+01 6.85035e+01 ) ( 1.566614e+01 6.850352e+01 ) ( 1.566612e+01 6.850356e+01 ) ( 1.566609e+01 6.850362e+01 ) ( 1.566607e+01 6.850366e+01 ) ( 1.566604e+01 6.850371e+01 ) ( 1.566599e+01 6.850377e+01 ) ( 1.566594e+01 6.850382e+01 ) ( 1.566588e+01 6.850387e+01 ) ( 1.566586e+01 6.85039e+01 ) ( 1.566585e+01 6.85039e+01 ) ( 1.566581e+01 6.850394e+01 ) ( 1.566574e+01 6.8504e+01 ) ( 1.566523e+01 6.850513e+01 ) ( 1.566494e+01 6.850599e+01 ) ( 1.56643e+01 6.85067e+01 ) ( 1.566436e+01 6.850792e+01 ) ( 1.566477e+01 6.850909e+01 ) ( 1.566542e+01 6.850997e+01 ) ( 1.566653e+01 6.851095e+01 ) ( 1.566757e+01 6.851136e+01 ) ( 1.566519e+01 6.851206e+01 ) ( 1.566233e+01 6.851282e+01 ) ( 1.565931e+01 6.851348e+01 ) ( 1.565747e+01 6.851404e+01 ) ( 1.56569e+01 6.851456e+01 ) ( 1.565564e+01 6.851513e+01 ) ( 1.565537e+01 6.851573e+01 ) ( 1.565498e+01 6.851684e+01 ) ( 1.565417e+01 6.851851e+01 ) ( 1.565357e+01 6.851951e+01 ) ( 1.56527e+01 6.852069e+01 ) ( 1.565252e+01 6.852154e+01 ) ( 1.565278e+01 6.852292e+01 ) ( 1.56532e+01 6.852451e+01 ) ( 1.565325e+01 6.852545e+01 ) ( 1.565219e+01 6.852591e+01 ) ( 1.565026e+01 6.852638e+01 ) ( 1.563159e+01 6.852833e+01 ) ( 1.562997e+01 6.852898e+01 ) ( 1.562843e+01 6.852985e+01 ) ( 1.562745e+01 6.853076e+01 ) ( 1.562753e+01 6.853179e+01 ) ( 1.562841e+01 6.85328e+01 ) ( 1.562849e+01 6.853381e+01 ) ( 1.562896e+01 6.853489e+01 ) ( 1.56299e+01 6.853607e+01 ) ( 1.562973e+01 6.853683e+01 ) ( 1.562736e+01 6.853733e+01 ) ( 1.562603e+01 6.85378e+01 ) ( 1.562601e+01 6.853876e+01 ) ( 1.562566e+01 6.853962e+01 ) ( 1.562488e+01 6.854043e+01 ) ( 1.562404e+01 6.854096e+01 ) ( 1.562372e+01 6.854115e+01 ) ( 1.562229e+01 6.854163e+01 ) ( 1.562178e+01 6.854187e+01 ) ( 1.562083e+01 6.854206e+01 ) ( 1.561859e+01 6.854251e+01 ) ( 1.561627e+01 6.854314e+01 ) ( 1.561482e+01 6.854343e+01 ) ( 1.561124e+01 6.854345e+01 ) ( 1.560934e+01 6.854276e+01 ) ( 1.560736e+01 6.854197e+01 ) ( 1.560321e+01 6.854166e+01 ) ( 1.560034e+01 6.85405e+01 ) ( 1.559831e+01 6.85398e+01 ) ( 1.559739e+01 6.853931e+01 ) ( 1.559685e+01 6.853836e+01 ) ( 1.559635e+01 6.853687e+01 ) ( 1.55959e+01 6.853558e+01 ) ( 1.559515e+01 6.853495e+01 ) ( 1.559398e+01 6.853448e+01 ) ( 1.558902e+01 6.853403e+01 ) ( 1.558778e+01 6.853405e+01 ) ( 1.558151e+01 6.853565e+01 ) ( 1.556894e+01 6.853802e+01 ) ( 1.556823e+01 6.854002e+01 ) ( 1.556285e+01 6.85437e+01 ) ( 1.555578e+01 6.854567e+01 ) ( 1.554587e+01 6.854611e+01 ) ( 1.545325e+01 6.854724e+01 ) ( 1.54532e+01 6.854724e+01 ) ( 1.544158e+01 6.854737e+01 ) ( 1.543e+01 6.854475e+01 ) ( 1.542389e+01 6.853784e+01 ) ( 1.542306e+01 6.853501e+01 ) ( 1.542103e+01 6.853298e+01 ) ( 1.541931e+01 6.853184e+01 ) ( 1.541015e+01 6.853047e+01 ) ( 1.540967e+01 6.853039e+01 ) ( 1.540828e+01 6.852964e+01 ) ( 1.540573e+01 6.852815e+01 ) ( 1.540356e+01 6.852704e+01 ) ( 1.540365e+01 6.852651e+01 ) ( 1.540521e+01 6.852482e+01 ) ( 1.540532e+01 6.852437e+01 ) ( 1.540516e+01 6.852373e+01 ) ( 1.540502e+01 6.852255e+01 ) ( 1.540576e+01 6.852144e+01 ) ( 1.540753e+01 6.852038e+01 ) ( 1.540907e+01 6.851935e+01 ) ( 1.541136e+01 6.851862e+01 ) ( 1.541443e+01 6.851778e+01 ) ( 1.541701e+01 6.851736e+01 ) ( 1.542062e+01 6.851665e+01 ) ( 1.542067e+01 6.851468e+01 ) ( 1.542428e+01 6.851372e+01 ) ( 1.542366e+01 6.851239e+01 ) ( 1.542282e+01 6.851197e+01 ) ( 1.542279e+01 6.851076e+01 ) ( 1.542319e+01 6.850985e+01 ) ( 1.542338e+01 6.850953e+01 ) ( 1.54246e+01 6.850849e+01 ) ( 1.542557e+01 6.850793e+01 ) ( 1.542605e+01 6.850734e+01 ) ( 1.542601e+01 6.850674e+01 ) ( 1.5426e+01 6.850598e+01 ) ( 1.542687e+01 6.850525e+01 ) ( 1.542828e+01 6.850387e+01 ) ( 1.542787e+01 6.850271e+01 ) ( 1.542696e+01 6.850228e+01 ) ( 1.542651e+01 6.85017e+01 ) ( 1.54237e+01 6.850093e+01 ) ( 1.542097e+01 6.850008e+01 ) ( 1.541994e+01 6.849963e+01 ) ( 1.541849e+01 6.849938e+01 ) ( 1.541732e+01 6.849924e+01 ) ( 1.541585e+01 6.849909e+01 ) ( 1.541445e+01 6.849898e+01 ) ( 1.541271e+01 6.849881e+01 ) ( 1.541153e+01 6.849849e+01 ) ( 1.541062e+01 6.84981e+01 ) ( 1.54099e+01 6.849754e+01 ) ( 1.540923e+01 6.849698e+01 ) ( 1.540873e+01 6.849654e+01 ) ( 1.540814e+01 6.849604e+01 ) ( 1.540752e+01 6.849553e+01 ) ( 1.540682e+01 6.849503e+01 ) ( 1.54063e+01 6.84945e+01 ) ( 1.540596e+01 6.849412e+01 ) ( 1.540585e+01 6.849399e+01 ) ( 1.540557e+01 6.849349e+01 ) ( 1.540637e+01 6.849297e+01 ) ( 1.540764e+01 6.849275e+01 ) ( 1.540935e+01 6.849263e+01 ) ( 1.541062e+01 6.849252e+01 ) ( 1.541215e+01 6.84924e+01 ) ( 1.541345e+01 6.849238e+01 ) ( 1.541494e+01 6.849243e+01 ) ( 1.541629e+01 6.849251e+01 ) ( 1.541768e+01 6.849261e+01 ) ( 1.542092e+01 6.84932e+01 ) ( 1.54279e+01 6.84916e+01 ) ( 1.542852e+01 6.849039e+01 ) ( 1.542257e+01 6.848963e+01 ) ( 1.541851e+01 6.848625e+01 ) ( 1.541858e+01 6.848574e+01 ) ( 1.541843e+01 6.848522e+01 ) ( 1.541817e+01 6.848471e+01 ) ( 1.541767e+01 6.848428e+01 ) ( 1.541674e+01 6.848394e+01 ) ( 1.541549e+01 6.848378e+01 ) ( 1.541439e+01 6.848355e+01 ) ( 1.541321e+01 6.848326e+01 ) ( 1.541259e+01 6.848284e+01 ) ( 1.541209e+01 6.848238e+01 ) ( 1.541162e+01 6.848191e+01 ) ( 1.541125e+01 6.848147e+01 ) ( 1.541092e+01 6.848095e+01 ) ( 1.541032e+01 6.84804e+01 ) ( 1.540958e+01 6.847987e+01 ) ( 1.540911e+01 6.847942e+01 ) ( 1.540873e+01 6.847895e+01 ) ( 1.540816e+01 6.847849e+01 ) ( 1.540771e+01 6.847799e+01 ) ( 1.540661e+01 6.847704e+01 ) ) ) ) ] ;
    schema:addressCountry pa-country:NO ;
    pa:coastalOrMarine 1 ;
    pa:countryName "Norway" ;
    pa:designationStatus "Designated site" ;
    pa:designationType eea-desig:NO01 ;
    pa:eeaSiteId 183154 ;
    pa:geometryType "polygon" ;
    pa:identifierNamespace "http://www.miljodirektoratet.no/naturbase" ;
    pa:iucnCategory pa-iucn:II ;
    pa:iucnCategoryLabel "National Park" ;
    pa:legalFoundationYear "2003"^^xsd:gYear ;
    pa:majorEcosystemType "Marine and terrestrial" ;
    pa:nationalSiteId "VV00002196" ;
    pa:protectedSiteLocalId "VV00002196" ;
    pa:protectedSiteNamespace "http://www.miljodirektoratet.no/naturbase" ;
    pa:regionCode "NO" ;
    pa:reportingDataset "https://kartkatalog.geonorge.no/metadata/5857ec0a-8d2c-4cd8-baa2-0dc54ae213b4" ;
    pa:reportingDate "2026-12-03" ;
    pa:shapeAreaSquareDegrees 1.12638e-02 ;
    pa:shapeLengthDegrees 7.076905e-01 ;
    pa:siteAreaHectares 5.1327e+03 ;
    pa:siteName "Møysalen" ;
    pa:spatialDataAccess "public" ;
    pa:spatialResolution "Scale larger 100K" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: EMODnet-compliant nationally designated area
description: 'GeoJSON Feature profile that reproduces the attribute set of the EMODnet
  Human Activities layer `emodnet:nationallydesignatedareas` (EEA Nationally Designated
  Areas, formerly CDDA) with the service''s published field names and primitive types.
  All 36 attributes are present on every feature (null where the value is not known),
  so a client written against the EMODnet WFS reads this API''s features unchanged.

  '
$defs:
  Feature:
    allOf:
    - $ref: https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet/schema.yaml#/$defs/Feature
    - type: object
      properties:
        id:
          description: 'Feature id. Equals `properties.natdaid` when the site has
            an EEA id; for sites not yet reported to the EEA (natdaid null) it is
            `<countrycod>-<nationalid>`, e.g. `NO-VV00003931`.

            '
          type:
          - integer
          - string
        properties:
          type: object
          additionalProperties: false
          required:
          - natdaid
          - countrycod
          - country
          - regioncode
          - sitename
          - legalfound
          - localid
          - namespace
          - versionid
          - metadata_v
          - metadata_b
          - metadata_s
          - metadata_f
          - metadata_1
          - geomtype
          - id
          - coast_mar
          - nationalid
          - designated
          - designatio
          - iucncatego
          - iucndesc
          - iucnlink
          - sitearea
          - majorecosy
          - marinearea
          - spatialdat
          - spatialres
          - pslocalid
          - psnamespac
          - psversioni
          - remark
          - shape_leng
          - shape_area
          properties:
            natdaid:
              description: EEA site identifier (Norwegian source field cddaId). Null
                for sites not yet reported to the EEA.
              type:
              - integer
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/eeaSiteId
            countrycod:
              description: ISO 3166-1 alpha-2 country code.
              type: string
              pattern: ^[A-Z]{2}$
              x-jsonld-id: https://schema.org/addressCountry
              x-jsonld-type: '@vocab'
              x-jsonld-vocab: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/country/
            country:
              description: Country name in English, as published by EMODnet.
              type: string
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/countryName
            regioncode:
              description: Reporting region code; for Norway equal to the country
                code.
              type: string
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/regionCode
            sitename:
              type: string
              minLength: 1
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/siteName
            legalfound:
              description: Year of the legal act that designated the site.
              type:
              - integer
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/legalFoundationYear
              x-jsonld-type: http://www.w3.org/2001/XMLSchema#gYear
            localid:
              description: INSPIRE local identifier of the site (the national site
                id).
              type: string
              x-jsonld-id: http://purl.org/dc/terms/identifier
            namespace:
              description: INSPIRE namespace of the local identifier.
              type: string
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/identifierNamespace
            versionid:
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/versionId
            metadata_v:
              description: EEA reporting-chain field (URL of the reported dataset
                snapshot). See the description for how the Seadots view fills it.
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/reportingDataset
            metadata_b:
              description: EEA reporting-chain field (date, ISO 8601, optionally suffixed
                with Z).
              type:
              - string
              - 'null'
              pattern: ^\d{4}-\d{2}-\d{2}Z?$
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/reportingDate
            metadata_s:
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/reportingStatus
            metadata_f:
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/reportingFlag
            metadata_1:
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/reportingNote
            geomtype:
              type: string
              enum:
              - polygon
              - point
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/geometryType
            id:
              description: 'EEA database row id. Not derivable from national sources;
                null in the Seadots view. In the JSON-LD uplift it is renamed to `_emodnetRowId`
                first (semantic-uplift.yaml), because under the GeoJSON `@nest` context
                `id` would be the Feature''s own `@id`.

                '
              type:
              - integer
              - 'null'
            coast_mar:
              description: 1 when the site is coastal or marine. EMODnet keeps only
                such sites.
              type: integer
              enum:
              - 0
              - 1
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/coastalOrMarine
            nationalid:
              description: National site identifier (Norway naturvernId, e.g. VV00003080).
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/nationalSiteId
            designated:
              type: string
              enum:
              - Designated site
              - Designated Site
              - Proposed site
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/designationStatus
            designatio:
              description: EEA designation type code, bound to http://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue/{code}.
              type: string
              pattern: ^[A-Z]{2}[0-9A-Z]{2,3}$
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/designationType
              x-jsonld-type: '@vocab'
              x-jsonld-vocab: http://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue/
            iucncatego:
              type: string
              enum:
              - Ia
              - Ib
              - II
              - III
              - IV
              - V
              - VI
              - notReported
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/iucnCategory
              x-jsonld-type: '@vocab'
              x-jsonld-vocab: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/iucn/
            iucndesc:
              type: string
              enum:
              - Strict Nature Reserve
              - Wilderness Area
              - National Park
              - Natural Monument or Feature
              - Habitat/Species Management Area
              - Protected Landscape/ Seascape
              - Protected area with sustainable use of natural resources
              - Not reported
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/iucnCategoryLabel
            iucnlink:
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/iucnCategoryReference
              x-jsonld-type: '@id'
            sitearea:
              description: Site area in hectares.
              type:
              - number
              - 'null'
              minimum: 0
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/siteAreaHectares
              x-jsonld-type: http://www.w3.org/2001/XMLSchema#double
            majorecosy:
              type: string
              enum:
              - Marine
              - Marine and terrestrial
              - Terrestrial
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/majorEcosystemType
            marinearea:
              description: Marine share of the site area, in per cent.
              type:
              - number
              - 'null'
              minimum: 0
              maximum: 100
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/marineAreaPercent
              x-jsonld-type: http://www.w3.org/2001/XMLSchema#double
            spatialdat:
              type: string
              enum:
              - public
              - restricted
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/spatialDataAccess
            spatialres:
              type: string
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/spatialResolution
            pslocalid:
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/protectedSiteLocalId
            psnamespac:
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/protectedSiteNamespace
            psversioni:
              type:
              - string
              - 'null'
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/protectedSiteVersionId
            remark:
              type:
              - string
              - 'null'
              x-jsonld-id: http://www.w3.org/2000/01/rdf-schema#comment
            shape_leng:
              description: Perimeter in degrees, computed planar on the CRS84 geometry
                (as EMODnet does).
              type: number
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/shapeLengthDegrees
              x-jsonld-type: http://www.w3.org/2001/XMLSchema#double
            shape_area:
              description: Area in square degrees, computed planar on the CRS84 geometry
                (as EMODnet does).
              type: number
              x-jsonld-id: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/shapeAreaSquareDegrees
              x-jsonld-type: http://www.w3.org/2001/XMLSchema#double
  FeatureCollection:
    description: A FeatureCollection whose every member is a Feature of this profile.
    allOf:
    - $ref: https://opengeospatial.github.io/bblocks/annotated-schemas/geo/features/featureCollection/schema.yaml
    - type: object
      properties:
        features:
          type: array
          items:
            $ref: '#/$defs/Feature'
oneOf:
- $ref: '#/$defs/Feature'
- $ref: '#/$defs/FeatureCollection'
x-jsonld-extra-terms:
  _emodnetRowId: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/eeaRowId
x-jsonld-prefixes:
  pa: https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/
  schema: https://schema.org/
  xsd: http://www.w3.org/2001/XMLSchema#
  dcterms: http://purl.org/dc/terms/
  rdfs: http://www.w3.org/2000/01/rdf-schema#
x-bblocks-metadata:
  itemIdentifier: ogc.hosted.seadots.protected-area.emodnet-nationally-designated-area
  register: https://ogcincubator.github.io/bblocks-seadots/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-10'

```

Links to the schema:

* YAML version: [schema.yaml](https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/schema.json)
* JSON version: [schema.json](https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/schema.yaml)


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
        "href": {
          "@type": "@id",
          "@id": "oa:hasTarget"
        },
        "rel": {
          "@context": {
            "@base": "http://www.iana.org/assignments/relation/"
          },
          "@id": "http://www.iana.org/assignments/relation",
          "@type": "@id"
        },
        "type": "dct:type",
        "hreflang": "dct:language",
        "title": "rdfs:label",
        "length": "dct:extent"
      },
      "@id": "rdfs:seeAlso"
    },
    "_emodnetRowId": "pa:eeaRowId",
    "geojson": "https://purl.org/geojson/vocab#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "oa": "http://www.w3.org/ns/oa#",
    "dct": "http://purl.org/dc/terms/",
    "dcterms": "http://purl.org/dc/terms/",
    "schema": "https://schema.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "prov": "http://www.w3.org/ns/prov#",
    "foaf": "http://xmlns.com/foaf/0.1/",
    "pa": "https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/",
    "pa-country": "pa:country/",
    "pa-iucn": "pa:iucn/",
    "eea-desig": "http://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue/",
    "eu-country": "http://publications.europa.eu/resource/authority/country/",
    "inspire-iucn": "http://inspire.ec.europa.eu/codelist/IUCNCategoriesValue/",
    "natdaid": "pa:eeaSiteId",
    "countrycod": {
      "@context": {
        "@vocab": "https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/country/"
      },
      "@id": "schema:addressCountry",
      "@type": "@vocab"
    },
    "country": "pa:countryName",
    "regioncode": "pa:regionCode",
    "sitename": "pa:siteName",
    "legalfound": {
      "@id": "pa:legalFoundationYear",
      "@type": "xsd:gYear"
    },
    "localid": "dct:identifier",
    "namespace": "pa:identifierNamespace",
    "versionid": "pa:versionId",
    "metadata_v": "pa:reportingDataset",
    "metadata_b": "pa:reportingDate",
    "metadata_s": "pa:reportingStatus",
    "metadata_f": "pa:reportingFlag",
    "metadata_1": "pa:reportingNote",
    "geomtype": "pa:geometryType",
    "coast_mar": "pa:coastalOrMarine",
    "nationalid": "pa:nationalSiteId",
    "designated": "pa:designationStatus",
    "designatio": {
      "@context": {
        "@vocab": "http://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue/"
      },
      "@id": "pa:designationType",
      "@type": "@vocab"
    },
    "iucncatego": {
      "@context": {
        "@vocab": "https://w3id.org/ogc/hosted/seadots/emodnet-protected-area/iucn/"
      },
      "@id": "pa:iucnCategory",
      "@type": "@vocab"
    },
    "iucndesc": "pa:iucnCategoryLabel",
    "iucnlink": {
      "@id": "pa:iucnCategoryReference",
      "@type": "@id"
    },
    "sitearea": {
      "@id": "pa:siteAreaHectares",
      "@type": "xsd:double"
    },
    "majorecosy": "pa:majorEcosystemType",
    "marinearea": {
      "@id": "pa:marineAreaPercent",
      "@type": "xsd:double"
    },
    "spatialdat": "pa:spatialDataAccess",
    "spatialres": "pa:spatialResolution",
    "pslocalid": "pa:protectedSiteLocalId",
    "psnamespac": "pa:protectedSiteNamespace",
    "psversioni": "pa:protectedSiteVersionId",
    "remark": "rdfs:comment",
    "shape_leng": {
      "@id": "pa:shapeLengthDegrees",
      "@type": "xsd:double"
    },
    "shape_area": {
      "@id": "pa:shapeAreaSquareDegrees",
      "@type": "xsd:double"
    },
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://ogcincubator.github.io/bblocks-seadots/build/annotated/hosted/seadots/protected-area/emodnet-nationally-designated-area/context.jsonld)

## Sources

* [EMODnet nationallydesignatedareas feature type (DescribeFeatureType)](https://ows.emodnet-humanactivities.eu/wfs?request=DescribeFeatureType&typeName=emodnet:nationallydesignatedareas)
* [EEA Nationally designated areas (CDDA/NatDA)](https://www.eea.europa.eu/en/datahub/datahubitem-view/f60cec02-6494-4d08-b12d-17a37012cb28)
* [Eionet designation type codes](https://dd.eionet.europa.eu/vocabulary/cdda/designationTypeCodeValue)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/ogcincubator/bblocks-seadots](https://github.com/ogcincubator/bblocks-seadots)
* Path: `_sources/protected-area/emodnet-nationally-designated-area`

