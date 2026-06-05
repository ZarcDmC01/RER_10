import scrapy
from scrapy import Request

class MangaSpider(scrapy.Spider):

    name = "Manga"
    start_urls = ['https://myanimelist.net/manga.php']

    def parse(self, response):
        xp = "//div[@id='horiznav_nav']//li/a/@href"
        for url in response.xpath(xp).extract():
            yield Request(url, callback=self.parse_manga_list_page)

    def parse_manga_list_page(self, response):
        for tr_sel in response.css('div.js-categories-seasonal tr ~ tr'):
            yield {
                "title": tr_sel.css('a[id] strong::text').extract_first().strip(),
                "synopsis": tr_sel.css("div.pt4::text").extract_first(),
                "type_": tr_sel.css('td:nth-child(3)::text').extract_first().strip(),
                "volumes": tr_sel.css('td:nth-child(4)::text').extract_first().strip(),
                "rating": tr_sel.css('td:nth-child(5)::text').extract_first().strip()
            }

        next_urls = response.xpath("//span[@class='bgColor1']//a/@href").extract()
        for next_url in next_urls:
            yield Request(response.urljoin(next_url), callback=self.parse_manga_list_page)