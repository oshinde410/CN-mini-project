document.getElementById("uploadForm").onsubmit = async (e) => {
    e.preventDefault();

    let formData = new FormData(e.target);

    let res = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    let data = await res.json();
    alert("Uploaded! Hash: " + data.hash);
};

async function searchFile() {
    let query = document.getElementById("search").value;

    let res = await fetch("/search?q=" + query);
    let data = await res.json();

    let div = document.getElementById("results");
    div.innerHTML = "";

    data.forEach(file => {
        div.innerHTML += `
            <p>
                ${file.name}
                <button onclick="download('${file.hash}')">Download</button>
            </p>
        `;
    });
}

function download(hash) {
    window.location = "/download/" + hash;
}