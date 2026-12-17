// Демо в духе Apple: видео играют только на экране, главы переключают экран телефона
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
  const load = v => { if (v.dataset.src && !v.src) { v.src = v.dataset.src; v.preload = 'auto' } }
  const play = v => { if (reduce) return; load(v); v.play().catch(() => {}) }

  // видео первого экрана и мобильных глав: играют, пока видны
  const seen = new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? play(e.target) : e.target.pause()), { threshold: .25 })
  document.querySelectorAll('.stage-video, .ch-phone video, .live-video').forEach(v => seen.observe(v))

  // телефон на первом экране показывает ту же партию, что доска: идёт за таймлапсом и подстраивается при расхождении
  const board = document.querySelector('.stage-video')
  const phone = document.querySelector('.stage-phone video')
  if (board && phone) {
    const align = () => { if (Math.abs(phone.currentTime - board.currentTime) > .12) phone.currentTime = board.currentTime }
    board.addEventListener('play', () => { align(); phone.play().catch(() => {}) })
    board.addEventListener('pause', () => phone.pause())
    board.addEventListener('timeupdate', align)
  }

  // главы на десктопе: активная та, что пересекает середину экрана
  const chs = [...document.querySelectorAll('.ch')]
  const vids = [...document.querySelectorAll('.ch-main video')]
  const wide = matchMedia('(min-width: 761px)')
  let cur = -1, inView = false
  function setCh(i) {
    if (i === cur) return
    cur = i
    chs.forEach((c, k) => c.classList.toggle('on', k === i))
    vids.forEach((v, k) => {
      v.classList.toggle('on', k === i)
      if (k === i) { v.currentTime = 0; if (inView) play(v) } else v.pause()
    })
  }
  // телефон глав играет, только пока блок глав на экране
  const box = document.querySelector('.ch-main')
  if (box) new IntersectionObserver(([e]) => {
    inView = e.isIntersecting
    const v = vids[cur]
    if (v) inView ? play(v) : v.pause()
  }).observe(box)
  const mid = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting && wide.matches) setCh(+e.target.dataset.ch) }),
    { rootMargin: '-50% 0px -50% 0px' })
  chs.forEach(c => mid.observe(c))
  // заранее подгрузить первое видео телефона, чтобы глава не начиналась с постера
  if (wide.matches) load(vids[0])
  if (wide.matches) setCh(0)

  try { lucide.createIcons() } catch (e) {}
})()
