# VocaCDL - The Vocaloid CD Locator

VocaCDL is a web-based tool to help vocaloid fans find online listings for their favorite vocaloid CDs faster.
The site allows users to locate their album of choice through querying VocaDB's album database, and pulls active listings from online web stores concurrently (via asyncio).

VocaCDL interacts with APIs from various popular online stores in order to provide this functionality. 
Currently, the following online stores are queried:

- mercari.jp (https://jp.mercari.com/)
- eBay.com (https://www.ebay.com/)
- suruga-ya.com (https://www.suruga-ya.com/) 

Note: suruga-ya.com is currently down for maintenance as of Dec 7th, 2026. As a result, VocaCDL will not retrieve results from suruga-ya.com until the site becomes active again.


## Deployment

VocaCDL is hosted live via Vercel, and can be accessed at the following link: https://voca-cdl.vercel.app/

## Tech Stack
[![Tech Stack](https://skillicons.dev/icons?i=py,flask,js,html,css)](https://skillicons.dev)

Basic frontend trifecta of HTML, CSS, and Javascript. Backend server-side scripts and web routes are written with Python/Flask.

## Special Thanks
VocaCDL makes usage of the following open-source APIs and owes much of its functionality to these services listed below.

- VocaDB API: https://wiki.vocadb.net/docs/public-api
- Mercapi: https://github.com/take-kun/mercapi
- eBay Browse API: https://developer.ebay.com/develop/api/buy/browse_api