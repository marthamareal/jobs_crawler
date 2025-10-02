# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class RemoteokJobsItem(scrapy.Item):
    # Job details
    job_title = scrapy.Field()
    company_name = scrapy.Field()
    job_description = scrapy.Field()
    salary_range = scrapy.Field()
    location = scrapy.Field()
    tags = scrapy.Field()
    company_logo = scrapy.Field()
    posting_date = scrapy.Field()
    application_link = scrapy.Field()
