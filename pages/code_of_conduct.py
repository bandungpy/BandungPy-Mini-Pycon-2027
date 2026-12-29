from typing import TypedDict

from fastapi import APIRouter, Request, Response

from core.jinja_template import templates

router = APIRouter()


class CoCMultiLang(TypedDict):
    section: str
    en: list[str]
    id: list[str]


COC: list[CoCMultiLang] = [
    {
        "section": "",
        "en": [
            "A code of conduct is a set of rules outlining the norms, rules, and responsibilities of, and or proper practices for an individual. By attending BandungPy Mini Pycon 2027, you agree with the Code of Conduct.",
        ],
        "id": [
            "Kode etik adalah seperangkat aturan yang menjelaskan norma, tanggung jawab, dan perilaku yang diharapkan dari setiap individu. Dengan menghadiri BandungPy Mini Pycon 2027, Anda menyetujui Kode Etik ini.",
        ],
    },
    {
        "section": "The Short Version",
        "en": [
            "PyCon ID is a community conference intended for collaboration in the developer community.",
            "We value the participation of each member of the Python community and want all attendees to have an enjoyable and fulfilling experience. Accordingly, all attendees are expected to show respect and courtesy to other attendees throughout the conference and at all conference events, whether officially sponsored by Python ID or not.",
            "To make clear what is expected, all delegates/attendees, speakers, exhibitors, organizers and volunteers at any PyCon event are required to conform to the following Code of Conduct. Organizers will enforce this code throughout the event.",
        ],
        "id": [
            "PyCon ID adalah konferensi komunitas yang bertujuan mendorong kolaborasi di antara komunitas developer.",
            "Kami menghargai partisipasi setiap anggota komunitas Python dan ingin semua peserta mendapatkan pengalaman yang menyenangkan dan bermakna. Karena itu, setiap peserta diharapkan untuk menghormati dan bersikap santun kepada peserta lain selama konferensi dan seluruh acaranya, baik yang diselenggarakan secara resmi oleh Python ID maupun tidak.",
            "Untuk memperjelas perilaku yang diharapkan, seluruh delegasi/peserta, pembicara, peserta pameran, penyelenggara, dan relawan di acara PyCon wajib mematuhi Kode Etik berikut. Penyelenggara akan menegakkan kode ini selama acara berlangsung.",
        ],
    },
    {
        "section": "The Long Version",
        "en": [
            "Harassment includes offensive verbal comments related to gender, gender identity and expression, sexual orientation, disability, physical appearance, body size, race, religion, status, sexual images in public spaces, deliberate intimidation, stalking, following, harassing photography or recording, sustained disruption of talks or other events, inappropriate physical contact, and unwelcome sexual attention.",
            "Spamming message such as making promotion, giving rude comments, or anything else that can cause any uncomfortable feeling to other participants is also prohibited. Please introduce yourself and be kind when trying to have conversation with other participants. If you are not one of our sponsor member, make sure you have their consent before giving promotion or something like that.",
            "Participants who are asked to stop any harassing behavior are expected to comply immediately.",
            "Be careful in the words that you choose. Remember that sexist,racist, and other exclusionary jokes can be offensive to those around you. Excessive swearing and offensive jokes are not appropriate for PyCon.",
            "Exhibitors in the expo hall, sponsor or vendor booths, or similar activities are also subject to the anti-harassment policy. In particular, exhibitors should not use sexualized images, activities, or other material. Booth staff (including volunteers) should not use sexualized clothing/uniforms/costumes, or otherwise create a sexualized environment.",
            "If a participant engages in harassing behavior, the conference organizers may take any action they deem appropriate, including warning the offender or expulsion from the conference with no refund. If you are being harassed, notice that someone else is being harassed, or have any other concerns, please contact a member of conference staff immediately.",
            "Conference staff can be identified by t-shirts/special badges/head sets.",
            "Conference staff will be happy to help participants contact hotel/venue security or local law enforcement, provide escorts, or otherwise assist those experiencing harassment to feel safe for the duration of the conference. We value your attendance.",
            "We expect participants to follow these rules at all conference venues and conference-related social events.",
        ],
        "id": [
            "Pelecehan mencakup komentar verbal yang menyinggung terkait gender, identitas dan ekspresi gender, orientasi seksual, disabilitas, penampilan fisik, ukuran tubuh, ras, agama, status; gambar seksual di ruang publik; intimidasi yang disengaja; penguntitan; mengikuti seseorang; fotografi atau perekaman yang melecehkan; gangguan berkelanjutan terhadap sesi atau acara lain; kontak fisik yang tidak pantas; serta perhatian seksual yang tidak diinginkan.",
            "Pesan spam, promosi, komentar kasar, atau hal lain yang membuat peserta lain merasa tidak nyaman juga dilarang. Perkenalkan diri dan bersikaplah ramah saat berbincang dengan peserta lain. Jika Anda bukan sponsor acara, pastikan mendapat persetujuan sebelum menawarkan promosi atau hal serupa.",
            "Peserta yang diminta untuk menghentikan perilaku melecehkan diharapkan segera mematuhinya.",
            "Pilih kata-kata dengan bijak. Ingat bahwa lelucon seksis, rasis, dan lelucon diskriminatif lainnya dapat menyinggung orang di sekitar Anda. Umpatan berlebihan dan lelucon yang menyinggung tidak pantas di PyCon.",
            "Peserta pameran di aula expo, stan sponsor atau vendor, dan kegiatan serupa juga wajib mematuhi kebijakan antipelecehan. Peserta pameran tidak boleh menggunakan gambar, aktivitas, atau materi bernuansa seksual. Staf stan (termasuk relawan) tidak boleh mengenakan pakaian/seragam/kostum bernuansa seksual atau menciptakan lingkungan yang mengarah ke sana.",
            "Jika peserta melakukan pelecehan, penyelenggara konferensi dapat mengambil tindakan yang dianggap tepat, termasuk memberi peringatan atau mengeluarkan pelaku dari konferensi tanpa pengembalian biaya. Jika Anda mengalami atau menyaksikan pelecehan, atau memiliki kekhawatiran lain, segera hubungi staf konferensi.",
            "Staf konferensi dapat dikenali melalui kaus, lencana khusus, atau headset.",
            "Staf konferensi siap membantu peserta menghubungi petugas keamanan hotel/lokasi atau aparat setempat, menyediakan pendamping, atau memberikan bantuan lain agar peserta yang mengalami pelecehan merasa aman selama konferensi. Kehadiran Anda sangat berarti bagi kami.",
            "Kami mengharapkan peserta mematuhi aturan ini di seluruh lokasi konferensi dan acara sosial yang berkaitan dengan konferensi.",
        ],
    },
    {
        "section": "Reporting an Incident",
        "en": [
            "If you believe that someone is violating the code of conduct or have any other concerns, please contact a member of the event staff immediately.",
            "They can be reached by emailing pycon-coc@python.or.id or direct messages us on social media. Please give titles about Reporting Code of Conduct Violation so we can immediately respond.",
            "On the conference day, you can also reporting a code of conduct violation by directly approaching one of our staff in the venue.",
            "We expect participants to respect each others and help us to keep the conference safe for everyone.",
        ],
        "id": [
            "Jika Anda merasa seseorang melanggar kode etik atau memiliki kekhawatiran lain, segera hubungi staf acara.",
            "Anda dapat menghubungi kami melalui email pycon-coc@python.or.id atau pesan langsung di media sosial. Gunakan subjek “Pelaporan Pelanggaran Kode Etik” agar kami dapat segera menindaklanjutinya.",
            "Pada hari konferensi, Anda juga dapat melaporkan pelanggaran kode etik dengan menemui staf kami di lokasi acara.",
            "Kami mengharapkan peserta saling menghormati dan membantu menjaga konferensi tetap aman bagi semua orang.",
        ],
    },
    {
        "section": "License",
        "en": [
            "This Code of Conduct is based on the PyCon US 2015 CoC, and is licensed under a Creative Commons Attribution 3.0 Unported License.",
        ],
        "id": [
            "Kode Etik ini didasarkan pada Kode Etik PyCon US 2015 dan dilisensikan dengan Creative Commons Attribution 3.0 Unported License.",
        ],
    },
]


@router.get("/code-of-conduct")
async def code_of_conduct_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request,
        "code_of_conduct.html",
        {"blocks": COC},
    )
