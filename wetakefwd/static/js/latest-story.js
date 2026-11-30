async function updateLatestStory() {
  const card = document.querySelector('.neo-story');
  const response = await fetch('/publication-feed.xml');
  if (!response.ok) return;
  const feed = new DOMParser().parseFromString(await response.text(), 'application/xml');
  const story = feed.querySelector('channel > item');
  if (!story || !card) return;
  const value = key => story.querySelector(key)?.textContent.trim();
  const link = new URL(value('link'));
  if (link.origin !== 'https://insights.wetakefwd.online' || !link.pathname.startsWith('/article/') || !value('title')) return;
  card.href = link.href;
  card.querySelector('h3').textContent = value('title');
  card.querySelector('p').textContent = value('description') || '';
  card.querySelector('small').textContent = 'LATEST / KNOWLEDGE & NEWS';
}
updateLatestStory().catch(() => { /* Keep the featured article when the feed is unavailable. */ });
