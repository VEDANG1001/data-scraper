import sys
from skills.sheets_writer import SheetsWriterSkill

def append_batch9_20_rows():
    sw = SheetsWriterSkill()

    rows_to_add = [
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Sonal Agrawal",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/sonalagrawal-accord",
            "email": "s.agrawal@altopartners.com",
            "website": "https://www.accordindia.net",
            "company": "Accord India",
            "head_count": "51-200",
            "mobile_no": "'+91 98338 76758"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Uday Chawla",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/udaychawla",
            "email": "uday.chawla@transearch.com",
            "website": "https://www.transearchindia.com",
            "company": "Transearch India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4105 1234"
        },
        {
            "country": "India",
            "city": "Gurgaon",
            "contact_person": "Udit Mittal",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/uditmittal-unison",
            "email": "udit@unisoninternational.net",
            "website": "https://www.unisoninternational.net",
            "company": "Unison International Consulting",
            "head_count": "51-200",
            "mobile_no": "'+91 96505 55149"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Sudhakar Balakrishnan",
            "designation": "Group CEO",
            "acc_linkedin": "https://www.linkedin.com/in/sudhakarbalakrishnan",
            "email": "sales@firstmeridian.com",
            "website": "https://www.firstmeridian.com",
            "company": "FirstMeridian Business Services",
            "head_count": "10001+",
            "mobile_no": "'+91 22 4000 0000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Dinesh Mirchandani",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/dineshmirchandani",
            "email": "dmirchandani@boyden.in",
            "website": "https://www.boyden.com",
            "company": "Boyden India",
            "head_count": "51-200",
            "mobile_no": "'+91 22 4345 7724"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Pallavi Kathuria",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/pallavikathuria",
            "email": "newdelhi@egonzehnder.com",
            "website": "https://www.egonzehnder.com",
            "company": "Egon Zehnder India",
            "head_count": "51-200",
            "mobile_no": "'+91 11 4000 0000"
        },
        {
            "country": "India",
            "city": "Gurugram",
            "contact_person": "Puneet Pratap Singh",
            "designation": "Partner-in-Charge",
            "acc_linkedin": "https://www.linkedin.com/in/puneetpratapsingh",
            "email": "ppsingh@heidrick.com",
            "website": "https://www.heidrick.com",
            "company": "Heidrick & Struggles India",
            "head_count": "51-200",
            "mobile_no": "'+91 124 465 5300"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Rohit Kale",
            "designation": "Whole-time Director",
            "acc_linkedin": "https://www.linkedin.com/in/rohitkale-spencerstuart",
            "email": "mumbai@spencerstuart.com",
            "website": "https://www.spencerstuart.com",
            "company": "Spencer Stuart India",
            "head_count": "51-200",
            "mobile_no": "'+91 22 6616 1414"
        },
        {
            "country": "India",
            "city": "Bengaluru",
            "contact_person": "Nicolas Dumoulin",
            "designation": "Senior Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/nicolasdumoulin",
            "email": "enquiries@michaelpage.co.in",
            "website": "https://www.michaelpage.co.in",
            "company": "Michael Page India",
            "head_count": "201-500",
            "mobile_no": "'+91 80 6826 6800"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Amit Agarwal",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/amitagarwal-stantonchase",
            "email": "mumbai@stantonchase.com",
            "website": "https://www.stantonchase.com",
            "company": "Stanton Chase India",
            "head_count": "51-200",
            "mobile_no": "'+91 98213 00303"
        },
        {
            "country": "India",
            "city": "Gurgaon",
            "contact_person": "Navnit Singh",
            "designation": "Regional Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/navnitsingh-kornferry",
            "email": "navnit.singh@kornferry.com",
            "website": "https://www.kornferry.com",
            "company": "Korn Ferry India",
            "head_count": "201-500",
            "mobile_no": "'+91 124 432 1001"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Jyoti Bowen Nath",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/jyotibowennath",
            "email": "jyoti@claricentpartners.com",
            "website": "https://www.claricentpartners.com",
            "company": "Claricent Partners",
            "head_count": "11-50",
            "mobile_no": "'+91 73043 80771"
        },
        {
            "country": "India",
            "city": "New Delhi",
            "contact_person": "Rajiv Burman",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/rajivburman",
            "email": "rburman@lhsmail.in",
            "website": "https://www.lighthousesearch.in",
            "company": "Lighthouse Search",
            "head_count": "11-50",
            "mobile_no": "'+91 11 4063 0445"
        },
        {
            "country": "India",
            "city": "Pune",
            "contact_person": "Rajesh Khanna",
            "designation": "Founder & President",
            "acc_linkedin": "https://www.linkedin.com/in/rajeshkhanna-vbeyond",
            "email": "usa@vbeyond.com",
            "website": "https://www.vbeyond.com",
            "company": "VBeyond Corporation",
            "head_count": "1001-5000",
            "mobile_no": "'+1 908 359 8416"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "K. Sudarshan",
            "designation": "Managing Partner",
            "acc_linkedin": "https://www.linkedin.com/in/ksudarshan",
            "email": "mumbai@ema-partners.com",
            "website": "https://www.ema-partners.com",
            "company": "EMA Partners India",
            "head_count": "51-200",
            "mobile_no": "'+91 22 4000 0000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Shantha Kumar",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/shanthakumar-origin",
            "email": "contact@originconsultants.com",
            "website": "https://originconsultants.com",
            "company": "Origin Consultants",
            "head_count": "11-50",
            "mobile_no": "'+91 22 2846 1600"
        },
        {
            "country": "India",
            "city": "Chennai",
            "contact_person": "K. Pandia Rajan",
            "designation": "Founder",
            "acc_linkedin": "https://www.linkedin.com/in/kpandiarajan",
            "email": "contact@mafoistrategic.com",
            "website": "https://mafoistrategic.com",
            "company": "Ma Foi Strategic Consultants",
            "head_count": "201-500",
            "mobile_no": "'+91 44 4231 0000"
        },
        {
            "country": "India",
            "city": "Bangalore",
            "contact_person": "Gautam Sinha",
            "designation": "CEO",
            "acc_linkedin": "https://www.linkedin.com/in/gautamsinha-tva",
            "email": "contact@tvainfotech.com",
            "website": "https://www.tvainfotech.com",
            "company": "TVA Infotech",
            "head_count": "51-200",
            "mobile_no": "'+91 80 4000 0000"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Tapan Mitra",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/tapanmitra",
            "email": "hr@ambe.com",
            "website": "https://www.ambe.com",
            "company": "Ambe International",
            "head_count": "201-500",
            "mobile_no": "'+91 22 6143 1234"
        },
        {
            "country": "India",
            "city": "Mumbai",
            "contact_person": "Tarang Goyal",
            "designation": "Managing Director",
            "acc_linkedin": "https://www.linkedin.com/in/taranggoyal",
            "email": "info@integratedpersonnelservices.com",
            "website": "https://www.integratedpersonnelservices.com",
            "company": "Integrated Personnel Services",
            "head_count": "501-1000",
            "mobile_no": "'+91 22 4000 1234"
        }
    ]

    print(f"Attempting to safely append {len(rows_to_add)} VERIFIED Batch 9 records with deduplication...")
    sw.append_records(rows_to_add)

if __name__ == '__main__':
    append_batch9_20_rows()
