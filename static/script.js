// .html document elements
const searchBtn = document.getElementById('album-search-btn');
const searchBar = document.getElementById('album-search-bar');
const resultsText = document.getElementById('resultsText');

const albumContainer = document.getElementById('album-container');
const albumTemplate = document.getElementById('album-template');

const listingContainer = document.getElementById('listing-container');
const listingTemplate = document.getElementById('listing-template');

// let selectedAlbum = null;

searchBtn.addEventListener('click', vocaDB_searchAlbum);
albumContainer.addEventListener('click', retrieveFromAPI);

async function vocaDB_searchAlbum() {
    try {
        searchBtn.disabled = true;

        const userString = searchBar.value.trim();
        const response = await fetch(`https://vocadb.net/api/albums?query=${encodeURIComponent(userString)}&maxResults=3&nameMatchMode=Auto&fields=MainPicture`);

        if(!response.ok) {
            throw new Error("Failed to fetch album resource.");
        }

        const data = await response.json();
        console.log(data);

        loadAlbumCards(data);
    
    }
    catch(error) {
        console.error(error);
    }
}

async function loadAlbumCards(data) {
    albumContainer.innerHTML = "";

    resultsText.textContent = `Found ${data.items.length} results.`;

    for(let i = 0; i < data.items.length; i++) {
        const clone = albumTemplate.content.cloneNode(true);

        clone.querySelector("button").hidden = false;
        clone.querySelector("img").src = data?.items[i]?.mainPicture?.urlSmallThumb ?? "/static/albumPlaceholder.jpg";
        clone.querySelector("h2").textContent = data.items[i].defaultName;
        clone.querySelector("h3").textContent = data.items[i].artistString;
        
        const btn = clone.querySelector("button");
        btn.dataset.albumId = data.items[i].id
        btn.dataset.albumTitle = data.items[i].defaultName;
        btn.dataset.albumArtist = data.items[i].artistString;

        albumContainer.appendChild(clone);
    }

    await sleep(1000);
    searchBtn.disabled = false;
}

async function retrieveFromAPI(event) {
    try {
        const clickedBtn = event.target.closest(".album-card");
        if(!clickedBtn) return;

        albumContainer.replaceChildren();

        const response = await fetch('/api/process', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id: clickedBtn.dataset.albumId, title: clickedBtn.dataset.albumTitle, artist: clickedBtn.dataset.albumArtist })
        });

        const result = await response.json();
        loadListingCards(result);

    } 
    catch (error) {
        console.error(error)
    }
}

function loadListingCards(result) {
    listingContainer.innerHTML = "";

    for(let i = 0; i < result.length; i++) {

        const clone = listingTemplate.content.cloneNode(true);

        clone.querySelector("a").href = result[i].url;
        clone.querySelector("button").hidden = false;
        clone.querySelector("img").src = result[i].image;
        clone.querySelector("h2").textContent = result[i].title;
        clone.querySelector("h3").textContent = result[i].price;

        listingContainer.appendChild(clone);
    }
}

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}