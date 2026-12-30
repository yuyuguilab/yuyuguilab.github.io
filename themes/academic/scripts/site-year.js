/* 注册 helper：当前年份，用于页脚与关于栏的版权行
   用法：{{ date_year }} → 2026
*/
hexo.extend.helper.register('date_year', function () {
  return new Date().getFullYear();
});
