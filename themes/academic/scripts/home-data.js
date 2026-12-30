/* 注册 helper：主页用的三组数据（论文、文章、有文章的分类）与篇数统计
   用法：{% set home = home_data() %}
     home.papers.latest   最新论文（新的在前），供主页开头与论文卡片使用
     home.papers.series   系列全目（按发表先后，no 从 1 起）
     home.articles        论文讲解之外的文章，新的在前，最多 6 篇
     home.topics          有文章的分类（slug / count / path）
     home.stats           { papers, posts }
     home.theory          “读理论”按钮指向的讲解帖 path；找不到为 null
   论文取自 layout 为 paper 的独立页（tools/gen_papers.py 生成，与已发布版本同步），
   封面与一句话摘要取自对应讲解帖的 og_image 与 description。
   论文卡片每项：no / noPad / title / path / date / doi / cover / description / explainerPath / explainerSlug
   description 与文章摘要都先截到句子边界（英文约 170 字符、中文约 76 字），卡片里不再靠样式硬截长段
*/

// 截到句子边界：窗口内（上限的一半到上限）有句末标点就取整句；否则在空格或逗号处断开并加省略号
function blurb(text) {
  var s = String(text || '').replace(/\s+/g, ' ').trim();
  var limit = /[\u4e00-\u9fff]/.test(s) ? 76 : 170;
  if (s.length <= limit) return s;
  var cut = s.slice(0, limit);
  var m = cut.match(/^(.*[。！？!?])[”’"']?\s*$/);
  if (m && m[1].length >= limit * 0.5) return m[1];
  var sp = Math.max(cut.lastIndexOf(' '), cut.lastIndexOf('，'), cut.lastIndexOf(';'), cut.lastIndexOf('；'));
  if (sp >= limit * 0.5) return cut.slice(0, sp) + '…';
  return cut + '…';
}

hexo.extend.helper.register('home_data', function () {
  var site = this.site;
  var cfg = (this.theme && this.theme.home) || {};
  var theorySlug = cfg.theory_slug || 'agi-fitting-theory';

  var posts = site.posts.toArray().sort(function (a, b) { return b.date - a.date; });

  var paperPages = site.pages.toArray().filter(function (p) {
    return p.layout === 'paper' && p.paper;
  }).sort(function (a, b) {
    var x = String(a.paper.first_published), y = String(b.paper.first_published);
    return x < y ? -1 : (x > y ? 1 : 0);
  });

  var series = paperPages.map(function (p, i) {
    var explainer = p.paper.explainer ? site.posts.findOne({ slug: p.paper.explainer }) : null;
    return {
      no: i + 1,
      // 补成两位的序号（01…13），模板里直接用；Nunjucks 的 format 过滤器在 Hexo 里不可用
      noPad: (i + 1 < 10 ? '0' : '') + (i + 1),
      slug: p.paper.slug,
      title: p.title,
      path: p.path,
      date: String(p.paper.first_published),
      doi: p.paper.doi,
      cover: explainer && explainer.og_image ? explainer.og_image : null,
      description: blurb((explainer && explainer.description) || p.description || ''),
      explainerPath: explainer ? explainer.path : null,
      explainerSlug: explainer ? explainer.slug : null,
    };
  });

  // 主页开头放最新一篇，下面的卡片从第二篇起，同一张封面不在一页里出现两次
  var latest = series.slice().reverse();
  var explainerSlugs = {};
  series.forEach(function (p) { if (p.explainerSlug) explainerSlugs[p.explainerSlug] = true; });

  var articles = posts.filter(function (post) { return !explainerSlugs[post.slug]; })
    .slice(0, 6)
    .map(function (post) {
      return { title: post.title, path: post.path, date: post.date, description: blurb(post.description || '') };
    });

  var topics = site.categories.toArray()
    .filter(function (c) { return c.posts && c.posts.length > 0; })
    .sort(function (a, b) { return b.posts.length - a.posts.length; })
    .map(function (c) { return { slug: c.slug, count: c.posts.length, path: c.path }; });

  var theory = site.posts.findOne({ slug: theorySlug });

  return {
    papers: { latest: latest, series: series },
    articles: articles,
    topics: topics,
    stats: { papers: series.length, posts: posts.length },
    theory: theory ? theory.path : null,
  };
});
