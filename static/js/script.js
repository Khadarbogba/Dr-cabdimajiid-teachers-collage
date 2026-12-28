// Sidebar
const sidebar = document.getElementById("sidebar");
const menuToggle = document.getElementById("menuToggle");
const closeSidebar = document.getElementById("closeSidebar");

menuToggle?.addEventListener("click", () => {
    sidebar?.classList.add("open");
});

closeSidebar?.addEventListener("click", () => {
    sidebar?.classList.remove("open");
});


// Modal
const studentModal = document.getElementById("studentModal");

document.getElementById("openModalBtn")?.addEventListener("click", () => {
    studentModal?.classList.add("active");
});

document.getElementById("closeModalBtn")?.addEventListener("click", () => {
    studentModal?.classList.remove("active");
});

document.getElementById("cancelModalBtn")?.addEventListener("click", () => {
    studentModal?.classList.remove("active");
});


// Search and Filter
const globalSearch = document.getElementById("globalSearch");
const deptFilter = document.getElementById("deptFilter");
const tableBody = document.getElementById("studentsTableBody");

function filterStudents() {
    const search = globalSearch.value.toLowerCase().trim();
    const department = deptFilter.value;

    const rows = tableBody.querySelectorAll("tr:not(.empty-row)");

    rows.forEach(row => {
        const text = row.textContent.toLowerCase();
        const dept = row.dataset.dept;

        row.style.display =
            text.includes(search) &&
            (department === "all" || dept === department)
                ? ""
                : "none";
    });
}

globalSearch?.addEventListener("input", filterStudents);
deptFilter?.addEventListener("change", filterStudents);