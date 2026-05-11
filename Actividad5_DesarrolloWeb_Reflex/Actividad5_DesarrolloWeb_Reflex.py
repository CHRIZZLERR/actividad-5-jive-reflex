import reflex as rx


REFERENCE_URL = "https://www.letsjive.io/?ref=landingfolio"
LANDINGFOLIO_URL = "https://www.landingfolio.com/inspiration/post/jive"


def blob(
    color: str,
    top: str = "auto",
    left: str = "auto",
    right: str = "auto",
    bottom: str = "auto",
    rotate: str = "0deg",
) -> rx.Component:
    return rx.box(
        position="absolute",
        top=top,
        left=left,
        right=right,
        bottom=bottom,
        width=["120px", "170px", "230px"],
        height=["75px", "105px", "135px"],
        background=color,
        border_radius="48% 52% 60% 40%",
        transform=f"rotate({rotate})",
        z_index="0",
        opacity="0.95",
    )


def navbar() -> rx.Component:
    return rx.hstack(
        rx.text(
            "jive",
            font_size="32px",
            font_weight="900",
            color="#111111",
            letter_spacing="-2px",
        ),
        rx.hstack(
            rx.link(
                rx.button(
                    "Login",
                    background="white",
                    color="#111111",
                    border="1px solid #E5E7EB",
                    border_radius="999px",
                    padding="10px 24px",
                    font_weight="600",
                    cursor="pointer",
                ),
                href=REFERENCE_URL,
                is_external=True,
            ),
            rx.link(
                rx.button(
                    "Sign up",
                    background="#111111",
                    color="white",
                    border_radius="999px",
                    padding="10px 24px",
                    font_weight="700",
                    cursor="pointer",
                ),
                href=REFERENCE_URL,
                is_external=True,
            ),
            spacing="3",
        ),
        width="100%",
        max_width="1180px",
        margin="0 auto",
        padding="22px 32px",
        justify="between",
        align="center",
        position="relative",
        z_index="2",
    )


def fake_qr() -> rx.Component:
    return rx.box(
        rx.text(
            "jive",
            font_size="18px",
            font_weight="900",
            color="#111111",
            background="white",
            padding="6px 12px",
            border_radius="8px",
        ),
        width="210px",
        height="210px",
        background="repeating-linear-gradient(45deg, #111 0px, #111 7px, #fff 7px, #fff 14px)",
        border="12px solid white",
        border_radius="18px",
        display="flex",
        align_items="center",
        justify_content="center",
        box_shadow="0 10px 25px rgba(0,0,0,0.20)",
    )


def qr_phone() -> rx.Component:
    return rx.box(
        rx.vstack(
            fake_qr(),
            rx.text(
                "letsjive.io",
                font_size="14px",
                font_weight="700",
                color="#111",
            ),
            spacing="4",
            align="center",
        ),
        width=["270px", "310px"],
        height=["470px", "540px"],
        background="linear-gradient(135deg, #F8C8FF, #FF7A5C, #8375FF)",
        border="14px solid #1E293B",
        border_radius="42px",
        display="flex",
        align_items="center",
        justify_content="center",
        transform="rotate(-8deg)",
        box_shadow="0 20px 35px rgba(0,0,0,0.23)",
    )


def keyboard() -> rx.Component:
    return rx.grid(
        *[
            rx.box(
                width="28px",
                height="20px",
                background="#E5E7EB",
                border_radius="4px",
            )
            for _ in range(24)
        ],
        columns="8",
        spacing="2",
        margin_top="18px",
    )


def message_phone() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.heading(
                "New Message",
                font_size="25px",
                font_weight="900",
                color="#111",
            ),
            rx.text("To: Breena Fain", font_size="13px", color="#3498DB"),
            rx.text(
                "Subject: Outbound Conference Connect",
                font_size="13px",
                color="#888",
            ),
            rx.box(height="1px", background="#E5E7EB", width="100%"),
            rx.text("Hey Breena,", font_size="15px", color="#111", width="100%"),
            rx.text(
                "Great connecting with you today at the Outbound Conference. "
                "Let’s set up a meeting soon.",
                font_size="15px",
                color="#333",
                line_height="1.5",
                width="100%",
            ),
            rx.text(
                "Best,\nGabe Caldwell",
                font_size="15px",
                color="#111",
                white_space="pre-line",
                width="100%",
            ),
            keyboard(),
            spacing="3",
            align="start",
            width="100%",
        ),
        width=["270px", "310px"],
        height=["470px", "540px"],
        background="#F8FAFC",
        border="14px solid #1E293B",
        border_radius="42px",
        padding="28px",
        transform="rotate(8deg)",
        box_shadow="0 20px 35px rgba(0,0,0,0.23)",
    )


def phones_section() -> rx.Component:
    return rx.flex(
        qr_phone(),
        message_phone(),
        justify="center",
        align="center",
        wrap="wrap",
        gap="20px",
        margin_top="70px",
        position="relative",
        z_index="2",
    )


def hero() -> rx.Component:
    return rx.box(
        blob("#FFC857", top="-30px", left="-50px", rotate="-25deg"),
        blob("#FF7A5C", top="120px", right="-40px", rotate="12deg"),
        blob("#00BFA6", top="410px", left="70px", rotate="-20deg"),
        blob("#8375FF", top="560px", right="120px", rotate="-12deg"),
        rx.vstack(
            rx.heading(
                "Don’t make connecting awkward",
                font_size=["44px", "60px", "74px"],
                line_height="0.95",
                text_align="center",
                font_weight="900",
                color="#111111",
                max_width="620px",
            ),
            rx.text(
                "No more fumbling for business cards or searching for lost "
                "contacts after an event. Jive makes it easy to exchange info "
                "and keep the conversation going straight from your inbox.",
                font_size="18px",
                color="#666666",
                text_align="center",
                max_width="650px",
                line_height="1.5",
            ),
            rx.link(
                rx.button(
                    "Sign up free",
                    background="#111111",
                    color="white",
                    border_radius="999px",
                    padding="18px 42px",
                    font_size="16px",
                    font_weight="800",
                    cursor="pointer",
                    margin_top="18px",
                ),
                href=REFERENCE_URL,
                is_external=True,
            ),
            phones_section(),
            spacing="5",
            align="center",
            padding_top="85px",
            padding_x="20px",
            position="relative",
            z_index="2",
        ),
        position="relative",
        overflow="hidden",
        min_height="1080px",
        background="white",
    )


def step_card(number: str, title: str, description: str, color: str) -> rx.Component:
    return rx.vstack(
        rx.box(
            rx.text(
                number,
                color="white",
                font_weight="900",
                font_size="22px",
            ),
            width="48px",
            height="48px",
            background=color,
            border_radius="16px",
            display="flex",
            align_items="center",
            justify_content="center",
            transform="rotate(-12deg)",
            margin_bottom="10px",
        ),
        rx.heading(
            title,
            font_size="22px",
            font_weight="900",
            color="#111",
            text_align="center",
        ),
        rx.text(
            description,
            font_size="16px",
            color="#666",
            text_align="center",
            line_height="1.5",
            max_width="310px",
        ),
        align="center",
        spacing="3",
    )


def how_it_works() -> rx.Component:
    return rx.box(
        blob("#0B9BD3", top="60px", left="-60px", rotate="-18deg"),
        blob("#73D3E3", top="190px", right="-50px", rotate="18deg"),
        rx.vstack(
            rx.heading(
                "Here’s how it works",
                font_size="36px",
                font_weight="900",
                color="#111",
                text_align="center",
            ),
            rx.text(
                "More jiving, less shocking.",
                font_size="17px",
                color="#777",
                text_align="center",
            ),
            rx.grid(
                step_card(
                    "1",
                    "Scan the QR code",
                    "When it’s time to swap info, have your new contact scan "
                    "your QR code with their phone camera.",
                    "#FFC857",
                ),
                step_card(
                    "2",
                    "Send a message",
                    "Your QR code is linked to a custom message you’ve created. "
                    "All they have to do is hit send.",
                    "#00BFA6",
                ),
                step_card(
                    "3",
                    "Follow-up from your inbox",
                    "At the end of the event, you can quickly scan your inbox "
                    "and reply to everyone you met.",
                    "#8375FF",
                ),
                columns="3",
                spacing="8",
                width="100%",
                max_width="1080px",
                margin_top="60px",
            ),
            rx.link(
                rx.button(
                    "Start jiving",
                    background="#111111",
                    color="white",
                    border_radius="999px",
                    padding="18px 42px",
                    font_size="16px",
                    font_weight="800",
                    cursor="pointer",
                    margin_top="48px",
                ),
                href=REFERENCE_URL,
                is_external=True,
            ),
            spacing="4",
            align="center",
            padding_y="130px",
            padding_x="20px",
            position="relative",
            z_index="2",
        ),
        id="how-it-works",
        position="relative",
        overflow="hidden",
        background="white",
    )


def footer() -> rx.Component:
    return rx.vstack(
        rx.text(
            "jive",
            font_size="36px",
            font_weight="900",
            color="#111",
            letter_spacing="-2px",
        ),
        rx.text(
            "Get connected and start jiving.",
            font_size="15px",
            color="#777",
            text_align="center",
        ),
        rx.hstack(
            rx.link(
                "About",
                href=REFERENCE_URL,
                is_external=True,
                color="#111",
                text_decoration="none",
            ),
            rx.link(
                "Privacy",
                href=REFERENCE_URL,
                is_external=True,
                color="#111",
                text_decoration="none",
            ),
            rx.link(
                "Terms",
                href=REFERENCE_URL,
                is_external=True,
                color="#111",
                text_decoration="none",
            ),
            rx.link(
                "Contact",
                href=REFERENCE_URL,
                is_external=True,
                color="#111",
                text_decoration="none",
            ),
            spacing="6",
            margin_top="20px",
        ),
        rx.text(
            "© 2026 Jive by Plain Sight Ventures",
            font_size="13px",
            color="#999",
            text_align="center",
        ),
        spacing="4",
        align="center",
        padding_y="90px",
        background="white",
    )


def index() -> rx.Component:
    return rx.box(
        navbar(),
        hero(),
        how_it_works(),
        footer(),
        background="white",
        color="#111",
        font_family="Inter, Arial, sans-serif",
    )


app = rx.App()
app.add_page(index, title="Jive Landing Page")