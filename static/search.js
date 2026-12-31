const searchBox = document.getElementById("search");
const rows = document.querySelectorAll("tbody tr");

searchBox.addEventListener("input", function () {
  const text = searchBox.value.toLowerCase();

  rows.forEach(function (row) {
    const rowText = row.textContent.toLowerCase();
    if (rowText.includes(text)) {
      row.style.display = "";
    } else {
      row.style.display = "none";
    }
  });
});