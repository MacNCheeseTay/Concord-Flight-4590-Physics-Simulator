# Sources (source_id -> document)

Every number in data/*.csv has a source_id from this list. Anything marked ESTIMATE is not published data: say so in your write-up.

- BEA_FINAL: BEA, *Accident on 25 July 2000 at La Patte d'Oie in Gonesse to the Concorde registered F-BTSC operated by Air France*, final report (English translation; French is the reference text). FAA-hosted copy: https://www.faa.gov/sites/faa.gov/files/2022-11/Concorde_Accident_Report.pdf . BEA page: https://bea.aero/fileadmin/documents/docspa/2000/f-sc000725a/htm/f-sc000725a.html (also lists Appendix 4, graphs of recorded data).
- BEA_INTERIM: BEA interim report, 10 July 2001. ERAU copy: https://libraryonline.erau.edu/online-full-text/ntsb/miscellaneous-reports/MR-f-sc00725ae2.pdf
- AEROSPACEWEB: Concorde specifications, https://aerospaceweb.org/aircraft/jetliner/concorde (secondary source)
- HERITAGE_OLY: Heritage Concorde, Olympus 593 Mk610 page, https://www.heritageconcorde.com/concorde-olympus-593-mk610-engines (secondary source)
- POLHAMUS_1966: E. C. Polhamus, *A concept of the vortex lift of sharp-edge delta wings based on a leading-edge-suction analogy*, NASA TN D-3767, 1966. https://ntrs.nasa.gov/api/citations/19670003842/downloads/19670003842.pdf
- POLHAMUS_1968: E. C. Polhamus, *Application of the leading-edge-suction analogy of vortex lift to the drag due to lift of sharp-edge delta wings*, NASA TN D-4739, 1968. https://ntrs.nasa.gov/citations/19680022518
- DRINKWATER_1966: F. J. Drinkwater III and L. S. Rolls (NASA Ames), *Flight Experience with the Ogee Wing at Low Speed*, AGARD Report 538, 1966 (ogee planform close to Concorde's). https://ntrs.nasa.gov/api/citations/19670020235/downloads/19670020235.pdf
- LEYMAN_1986: C. S. Leyman, *A Review of the Technical Development of Concorde*, Progress in Aerospace Sciences, vol. 23, 1986 (journal; may need a library).
- RECH_LEYMAN_1980: J. Rech and C. S. Leyman, *Concorde Aerodynamics and Associated Systems Development*, AIAA, 1980 (ISBN 1563473089).
- USSA_1976: *U.S. Standard Atmosphere, 1976*, NASA-TM-X-74335. https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/19770009539.pdf

## Notes
- fdr_extracts.csv: the report gives FDR "generated times". clock_utc_derived = generated_time - 44610.5 s, worked out by me from the interim report's pairing 97602.8 = 14:43:12.3 (it also matches the 100 kt callout, 97585 vs CVR 14:42:54.6). Treat that column as derived, not published.
- BEA flags FDR rows from 97673 onward as not representative (extreme roll). Don't validate against them.
- Wind 090 on runway 26R is a tailwind.
- The BEA synopsis: the aircraft flew about a minute at about 200 kt and 200 ft radio altitude, unable to gain height or speed. That is your main validation target.
