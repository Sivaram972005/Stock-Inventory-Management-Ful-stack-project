// Import Express framework
const express = require('express');

// Create an Express application
const app = express();

// Import path module (used to handle file paths)
const path = require('path');

// Serve static files from "public" folder
// This allows access to HTML, CSS, JS files directly
app.use(express.static('public'));

/* Default route (home page)
   When user visits http://localhost:3000/
   this will send dashboard.html */
app.get('/', (req, res) => {
    res.sendFile(
        path.join(__dirname, 'public', 'dashboard.html')
    );
});

/* Start server on port 3000 */
app.listen(3000, () => {
    console.log("Server running at http://localhost:3000");
});