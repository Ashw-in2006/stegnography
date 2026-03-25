<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SteganoCrypt – Secure Image Steganography System</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            line-height: 1.6;
            margin: 40px;
            background-color: #f9f9f9;
            color: #333;
        }
        h1, h2, h3 {
            color: #2c3e50;
        }
        code {
            background-color: #eee;
            padding: 5px;
            display: block;
            border-radius: 5px;
        }
        pre {
            background: #eee;
            padding: 10px;
            border-radius: 5px;
            overflow-x: auto;
        }
        ul {
            margin-left: 20px;
        }
    </style>
</head>
<body>

<h1>SteganoCrypt – Secure Image Steganography System</h1>

<h2>Overview</h2>
<p>
SteganoCrypt is a secure web-based application that combines <b>RSA public-key cryptography</b> 
with <b>Least Significant Bit (LSB) steganography</b> to enable confidential and covert data transmission.
</p>
<p>
The system encrypts a message using RSA and embeds the encrypted data into an image, ensuring both 
<b>data confidentiality</b> and <b>concealment</b>.
</p>

<h2>Key Features</h2>
<ul>
<li>RSA-based asymmetric encryption (2048-bit)</li>
<li>LSB image steganography for data hiding</li>
<li>Dual-layer security (Encryption + Steganography)</li>
<li>Encode and decode functionality</li>
<li>Web-based interface using Flask</li>
<li>Secure key-based message retrieval</li>
</ul>

<h2>System Workflow</h2>

<h3>Encoding Process</h3>
<ul>
<li>Generate RSA key pair (public and private keys)</li>
<li>Enter the secret message</li>
<li>Encrypt the message using the public key</li>
<li>Embed encrypted data into an image using LSB</li>
<li>Download the generated stego image</li>
</ul>

<h3>Decoding Process</h3>
<ul>
<li>Load the RSA private key</li>
<li>Upload the stego image</li>
<li>Extract hidden encrypted data</li>
<li>Decrypt using the private key</li>
<li>Retrieve the original message</li>
</ul>

<h2>Technologies Used</h2>
<ul>
<li><b>Frontend:</b> HTML, CSS, JavaScript</li>
<li><b>Backend:</b> Python (Flask)</li>
<li><b>Libraries:</b>
    <ul>
        <li>cryptography / rsa</li>
        <li>Pillow (PIL) for image processing</li>
    </ul>
</li>
</ul>

<h2>Project Structure</h2>
<pre>
steganography/
│
├── static/              
├── templates/           
├── app.py               
├── crypto_utils.py      
├── stego_utils.py       
├── requirements.txt     
└── README.md
</pre>

<h2>Installation and Setup</h2>

<h3>1. Clone the Repository</h3>
<code>git clone https://github.com/Ashw-in2006/stegnography.git</code>
<code>cd stegnography</code>

<h3>2. Install Dependencies</h3>
<code>pip install -r requirements.txt</code>

<h3>3. Run the Application</h3>
<code>python app.py</code>

<h3>4. Open in Browser</h3>
<code>http://127.0.0.1:5000/</code>

<h2>Algorithms Used</h2>

<h3>RSA Encryption</h3>
<ul>
<li>Asymmetric encryption using public/private keys</li>
<li>Ensures confidentiality of message</li>
</ul>

<h3>LSB Steganography</h3>
<ul>
<li>Embeds data in least significant bits of image pixels</li>
<li>Maintains visual integrity of image</li>
</ul>

<h2>Security Considerations</h2>
<ul>
<li>Encrypted data is hidden inside the image, providing dual protection</li>
<li>Incorrect private key results in decryption failure</li>
<li>Any modification to the stego image may corrupt embedded data</li>
</ul>

<h2>Known Issues</h2>
<ul>
<li>Decoding may fail if:
    <ul>
        <li>Incorrect private key is used</li>
        <li>Image is compressed or altered after encoding</li>
        <li>Data extraction mismatch occurs</li>
    </ul>
</li>
</ul>

<h2>Future Enhancements</h2>
<ul>
<li>Hybrid encryption (AES + RSA)</li>
<li>Advanced steganography techniques (DCT/DWT)</li>
<li>Error correction mechanisms</li>
<li>Support for multiple file formats</li>
<li>Deployment on cloud platforms</li>
</ul>

<h2>Applications</h2>
<ul>
<li>Secure communication systems</li>
<li>Military and intelligence data transfer</li>
<li>Digital watermarking</li>
<li>Cybersecurity systems</li>
</ul>

<h2>Screenshots</h2>
<img src="https://github.com/user-attachments/assets/77dd2632-0bee-43fb-84ed-fd9832eea59a" 
     alt="Project Screenshot" width="100%">

<h2>Contributing</h2>
<p>
Contributions are welcome. Please fork the repository and submit a pull request for improvements.
</p>

<h2>License</h2>
<p>This project is intended for educational purposes.</p>

<h2>Author</h2>
<p>
Ashwin R <br>
B.E Computer Science and Engineering
</p>

</body>
</html>
