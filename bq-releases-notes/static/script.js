document.addEventListener('DOMContentLoaded', function () {
  const refreshBtn = document.getElementById('refreshBtn');
  const spinner = document.getElementById('spinner');
  const modal = document.getElementById('tweetModal');
  const closeModal = document.getElementById('closeModal');
  const tweetText = document.getElementById('tweetText');
  const sendTweet = document.getElementById('sendTweet');

  refreshBtn.addEventListener('click', function () {
    spinner.classList.remove('hidden');
    // Simple reload; show spinner briefly
    setTimeout(() => {
      location.reload();
    }, 300);
  });

  // Open modal on tweet button click
  document.querySelectorAll('.tweetBtn').forEach(btn => {
    btn.addEventListener('click', function () {
      const text = btn.getAttribute('data-text');
      tweetText.value = text;
      modal.classList.remove('hidden');
    });
  });

  closeModal.addEventListener('click', function () {
    modal.classList.add('hidden');
  });

  // Send tweet via fetch
  sendTweet.addEventListener('click', function () {
    const text = tweetText.value.trim();
    if (!text) {
      alert('Tweet text cannot be empty');
      return;
    }
    fetch('/tweet', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ text })
    })
      .then(res => res.json())
      .then(data => {
        if (data.error) {
          alert('Error: ' + data.error);
        } else {
          alert('Tweet sent!');
        }
        modal.classList.add('hidden');
      })
      .catch(err => {
        alert('Network error');
        console.error(err);
        modal.classList.add('hidden');
      });
  });
});
