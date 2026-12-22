/* Cost Inflation Index: the one copy. Each July the CBDT notifies the next year's index; add it here and nothing else.

   TB.CII         the index by the year a tax year starts (2001 is 2001-02)
   TB.CII_LATEST  the last year in the table

   Read by prop-lib.js (TB.prop.CII, the property, gold and exemption pages), goal-inflation.js (the inflation
   calculator) and, at build time, taxjs.cii() for the tables tools/property.py and tools/goals.py print.

   Notified under section 48 of the Income-tax Act, 1961 and, from 1 April 2026, section 72(8) of the Income-tax Act,
   2025: 2001-02 to 2017-18 in notification 44/2017; 2025-26 is 376 (notification 70/2025), 2026-27 is 384
   (notification 85/2026, S.O. 3889(E), 15 July 2026). */
(function () {
  var TB = window.TB || (window.TB = {});
  TB.CII = { 2001: 100, 2002: 105, 2003: 109, 2004: 113, 2005: 117, 2006: 122, 2007: 129, 2008: 137, 2009: 148, 2010: 167,
    2011: 184, 2012: 200, 2013: 220, 2014: 240, 2015: 254, 2016: 264, 2017: 272, 2018: 280, 2019: 289, 2020: 301,
    2021: 317, 2022: 331, 2023: 348, 2024: 363, 2025: 376, 2026: 384 };
  TB.CII_LATEST = 2026;
})();
