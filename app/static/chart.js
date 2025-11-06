function renderWheel(spokes, cross) {
  const ctx = document.getElementById('wheelChart').getContext('2d');
  const data = [];
  for (let i = 0; i < spokes; i++) data.push(1);

  new Chart(ctx, {
    type: 'polarArea',
    data: {
      labels: Array.from({length: spokes}, (_, i) => `Спица ${i+1}`),
      datasets: [{
        data: data,
        backgroundColor: "rgba(42, 122, 228, 0.5)",
        borderColor: "#2a7ae4"
      }]
    },
    options: {
      plugins: {
        legend: { display: false },
        title: { display: true, text: `Схема спицовки (Cross = ${cross})` }
      }
    }
  });
}
