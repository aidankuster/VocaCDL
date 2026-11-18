// .html document elements
const searchBtn = document.getElementById('album-search-btn');
const searchBar = document.getElementById('album-search-bar');
/*const albumImage = document.getElementById('albumImage');
const albumName = document.getElementById('albumName');
const albumArtist = document.getElementById('albumArtist');*/
const resultsText = document.getElementById('resultsText');
const container = document.getElementById('album-container');
const template = document.getElementById('album-template');

let selectedAlbum = null;

searchBtn.addEventListener('click', vocaDB_searchAlbum);
container.addEventListener('click', sendToAPI);

async function vocaDB_searchAlbum() {
    try {
        searchBtn.disabled = true;

        const userString = searchBar.value.trim();
        const response = await fetch(`https://vocadb.net/api/albums?query=${encodeURIComponent(userString)}&maxResults=1&nameMatchMode=Auto&fields=MainPicture`);

        if(!response.ok) {
            throw new Error("Failed to fetch album resource.");
        }

        const data = await response.json();
        console.log(data);

        loadAlbumCards(data);

        /*const img = data.items[0].mainPicture.urlSmallThumb;
        albumImage.src = img;
        albumImage.style.display = "block";

        const alb_name = data.items[0].defaultName;
        albumName.textContent = alb_name;

        const art_name = data.items[0].artistString;
        albumArtist.textContent = art_name;

        selectBtn.hidden = false;

        await sleep(1000);
        searchBtn.disabled = false;*/
        
    }
    catch(error) {
        console.error(error);
    }
}

async function loadAlbumCards(data) {
    container.innerHTML = "";

    resultsText.textContent = `Found ${data.items.length} results.`;

    for(let i = 0; i < data.items.length; i++) {
        const clone = template.content.cloneNode(true);

        clone.querySelector("button").hidden = false;
        clone.querySelector("img").src = data.items[i].mainPicture.urlSmallThumb
        clone.querySelector("h2").textContent = data.items[i].defaultName;
        clone.querySelector("h3").textContent = data.items[i].artistString;
        
        const btn = clone.querySelector("button");
        btn.dataset.albumTitle = data.items[i].defaultName;
        btn.dataset.albumArtist = data.items[i].artistString;

        container.appendChild(clone);
    }

    await sleep(1000);
    searchBtn.disabled = false;
}

async function sendToAPI(event) {
    try {
        const clickedBtn = event.target.closest(".album-card");
        if(!clickedBtn) return;

        const response = await fetch('/api/process', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title: clickedBtn.dataset.albumTitle, artist: clickedBtn.dataset.albumArtist })
        });

        const result = await response.json();
        //console.log(result);
        //console.log("Type: ", typeof result, "Keys: ", Object.keys(result));
        alert(`Artist: ${result.artist} - Title: ${result.title}`);

    } 
    catch (error) {
        console.error(error)
    }
}

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}