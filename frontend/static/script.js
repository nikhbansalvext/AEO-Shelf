async function runQueries() {

    const categoryElement =
        document.getElementById("category");

    const brandElement =
        document.getElementById("brand");

    const productElement =
        document.getElementById("product");

    const loadingOverlay =
        document.getElementById("loadingOverlay");

    const runButton =
        document.getElementById("runButton");


    // Check that required elements exist
    if (!categoryElement || !brandElement || !productElement) {

        console.error("Required form element is missing.");

        alert("There is a problem with the form. Please refresh the page.");

        return;
    }


    const category = categoryElement.value;
    const brand = brandElement.value.trim();
    const product = productElement.value.trim();


    // Validate inputs
    if (!category) {

        alert("Please select a product category.");

        return;
    }

    if (!brand) {

        alert("Please enter the client brand.");

        return;
    }

    if (!product) {

        alert("Please enter the client product.");

        return;
    }


    console.log("Category:", category);
    console.log("Brand:", brand);
    console.log("Product:", product);


    loadingOverlay.style.display = "flex";
    runButton.disabled = true;


    try {

        const response = await fetch(
            "/run",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    category: category,
                    brand: brand,
                    product: product
                })
            }
        );


        const result = await response.json();

        console.log("Server response:", result);


        if (result.status === "success") {

            window.location.href = "/results";

        } else {

            alert(
                result.message ||
                "Something went wrong."
            );
        }


    } catch (err) {

        console.error("Request failed:", err);

        alert(
            "Something went wrong while running the benchmark."
        );


    } finally {

        loadingOverlay.style.display = "none";

        runButton.disabled = false;
    }
}