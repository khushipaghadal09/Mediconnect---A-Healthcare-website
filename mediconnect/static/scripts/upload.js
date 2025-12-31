const api_key = "cf46a5beded3e455ec2f45f15ec892de";

function change() {
    let y = document.getElementById('file');
    const reader = new FileReader();
    reader.onload = (event) => {
        const img = document.createElement('img');
        img.src = event.target.result;
        img.classList='max-h-56'
        document.getElementById('img').textContent = "";
        document.getElementById('img').appendChild(img);
    };
    reader.readAsDataURL(y.files[0]);
}

async function getexplain(url, file) {
    const animationdiv = document.getElementById("texttransition");
    console.log("Button clicked");

    const extractedText = await tes(file);

    const prompt = `The following text is extracted from a medical report. Please:

    1. Explain all medical terms and complex jargon in simple layman's terms so that a non-expert can understand. Keep explanations short, clear, and to the point. <br>
    2. Summarize the report findings concisely, avoiding unnecessary medical terminology. <br>
    3. Provide a suitable diet plan and lifestyle changes based on the report to help improve the user's health. <br>
    4. Keep the response easy to read and understand. <br>
    5. Do not use any special characters like *, #, or any markdown-style formatting. Respond in plain text only with <br> for new lines.
    
    Here is the text:
    ${extractedText}`;

    // Send the prompt to the AI
    await puter.ai.chat(prompt)
        .then(response => {
            animationdiv.classList.add("hidden");
            console.log("Response received:", response);
            document.getElementById("gentext").innerHTML = response;
        })
        .catch(error => {
            animationdiv.classList.add("hidden");
            console.error("Error:", error);
            document.getElementById("gentext").innerHTML = error.message || error;
        });
    console.log("End");
}

async function tes(file) {
    try {
        const result = await Tesseract.recognize(
            file,
            'eng',
            {
                logger: (m) => console.log(m)
            }
        );
        return result.data.text;
    } catch (error) {
        document.getElementById('status').textContent = `OCR failed: ${error.message}`;
    }
}

async function gettext(url) {
    console.log("Button clicked");
    try {
        const text = await puter.ai.img2txt(url);
        console.log("Response received:", text);
        return text;
    } catch (error) {
        console.error("Error:", error);
        document.getElementById("gentext").innerHTML = error.message || error;
        return;
    }
}

async function f2() {
    const animationdiv = document.getElementById("texttransition");
    animationdiv.classList.remove("hidden");

    let y = document.getElementById("file");
    let formdata = new FormData();
    formdata.append('image', y.files[0]);

    console.log("Uploading image...");
    let upload = await fetch(`https://api.imgbb.com/1/upload?&key=${api_key}`, {
        method: 'POST',
        body: formdata
    });

    console.log("Getting response...");
    let response = await upload.json();
    let url;
    if (response.success) {
        console.log("Image URL:", response.data.url);
        url = response.data.url;
        await getexplain(url, y.files[0]);
    }
}


async function final() {
    const animationdiv = document.getElementById("texttransition")
    document.getElementById('gentext').textContent = null
    document.getElementById('gentext').textContent = "Explainations will be here";
    document.getElementById('gentext').appendChild(animationdiv);
    animationdiv.classList.remove("hidden");
    
    let file = document.getElementById("file");
    
    res = await tes(file.files[0]);
    await puter.ai.chat(`The following text is extracted from a medical report. Please:
       
        Explain the complex or any medical jargons in simple,laymans terms so that a non-expert can understand and make it short also at last give proper diet or lifestyle changes based on the report.
        Here is the text ${res}`)
        .then(response => {
            response = String(response).replaceAll('#', '').replaceAll('*', '');            
            animationdiv.classList.add("hidden");
            document.getElementById('gentext').removeChild(animationdiv)
            console.log("Response received:", response);
            document.getElementById("gentext").innerHTML = response;
        })
        .catch(error => {
            animationdiv.classList.add("hidden");
            document.getElementById('gentext').removeChild(animationdiv)
            console.error("Error:", error);
            document.getElementById("gentext").innerHTML = error.message || error;
        });

}