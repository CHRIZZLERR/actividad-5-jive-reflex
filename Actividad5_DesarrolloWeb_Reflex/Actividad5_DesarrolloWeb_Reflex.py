import reflex as rx


FONT_STACK = "'Arial Rounded MT Bold', 'Inter', 'Arial', sans-serif"


def squiggle(
    color: str,
    top: str = "auto",
    left: str = "auto",
    right: str = "auto",
    bottom: str = "auto",
    rotate: str = "0deg",
    scale: str = "1",
) -> rx.Component:
    return rx.box(
        rx.box(
            width="95px",
            height="210px",
            background=color,
            border_radius="60px",
            transform="rotate(28deg)",
            position="absolute",
            left="30px",
            top="-10px",
        ),
        rx.box(
            width="95px",
            height="210px",
            background="white",
            border_radius="60px",
            transform="rotate(28deg)",
            position="absolute",
            left="72px",
            top="16px",
        ),
        rx.box(
            width="95px",
            height="210px",
            background=color,
            border_radius="60px",
            transform="rotate(28deg)",
            position="absolute",
            left="112px",
            top="-22px",
        ),
        rx.box(
            width="95px",
            height="210px",
            background="white",
            border_radius="60px",
            transform="rotate(28deg)",
            position="absolute",
            left="154px",
            top="8px",
        ),
        rx.box(
            width="95px",
            height="210px",
            background=color,
            border_radius="60px",
            transform="rotate(28deg)",
            position="absolute",
            left="194px",
            top="-18px",
        ),
        position="absolute",
        top=top,
        left=left,
        right=right,
        bottom=bottom,
        width="310px",
        height="210px",
        transform=f"rotate({rotate}) scale({scale})",
        z_index="0",
        overflow="hidden",
    )


def jive_logo(size: str = "34px") -> rx.Component:
    return rx.text(
        "jive",
        font_size=size,
        font_weight="900",
        font_family=FONT_STACK,
        color="#111111",
        letter_spacing="-3px",
        font_style="italic",
    )


def navbar() -> rx.Component:
    return rx.box(
        rx.box(
            jive_logo(),
            position="absolute",
            left="50%",
            top="50%",
            transform="translate(-50%, -50%)",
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
                    font_size="14px",
                    font_weight="700",
                    font_family=FONT_STACK,
                    cursor="pointer",
                    _hover={"background": "#F8F8F8"},
                ),
                href="/login",
            ),
            rx.link(
                rx.button(
                    "Sign up",
                    background="#111111",
                    color="white",
                    border_radius="999px",
                    padding="10px 24px",
                    font_size="14px",
                    font_weight="800",
                    font_family=FONT_STACK,
                    cursor="pointer",
                    _hover={"background": "#333333"},
                ),
                href="/login",
            ),
            spacing="3",
            position="absolute",
            right="32px",
            top="50%",
            transform="translateY(-50%)",
        ),
        width="100%",
        max_width="1180px",
        height="76px",
        margin="0 auto",
        position="relative",
        z_index="5",
    )


def qr_pattern() -> rx.Component:
    pattern = [
        1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0,
        1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1,
        1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1,
        0, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0,
        1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1,
        0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1,
        1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 1, 0,
        1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1,
        0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0,
        1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1,
        1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0,
        0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1,
    ]

    return rx.box(
        rx.grid(
            *[
                rx.box(
                    width="12px",
                    height="12px",
                    background="#111111" if value == 1 else "white",
                )
                for value in pattern
            ],
            columns="12",
            spacing="1",
        ),
        rx.box(
            width="58px",
            height="58px",
            background="linear-gradient(135deg, #FF7A5C, #8375FF)",
            border="4px solid white",
            border_radius="50%",
            position="absolute",
            top="50%",
            left="50%",
            transform="translate(-50%, -50%)",
        ),
        position="relative",
        background="white",
        padding="16px",
        border_radius="14px",
        box_shadow="0 8px 20px rgba(0,0,0,0.18)",
    )


def qr_phone() -> rx.Component:
    return rx.box(
        rx.vstack(
            qr_pattern(),
            rx.hstack(
                rx.text(
                    "jive",
                    font_size="18px",
                    font_weight="900",
                    font_family=FONT_STACK,
                    color="#111",
                    font_style="italic",
                ),
                rx.spacer(),
                rx.text(
                    "letsjive.io",
                    font_size="13px",
                    font_weight="700",
                    font_family=FONT_STACK,
                    color="#111",
                ),
                width="100%",
                padding_x="28px",
            ),
            spacing="4",
            align="center",
            width="100%",
        ),
        width=["285px", "330px"],
        height=["500px", "570px"],
        background=(
            "radial-gradient(circle at 20% 20%, #FF7A5C 0 12%, transparent 13%), "
            "radial-gradient(circle at 78% 18%, #8375FF 0 12%, transparent 13%), "
            "radial-gradient(circle at 35% 70%, #8375FF 0 14%, transparent 15%), "
            "radial-gradient(circle at 75% 80%, #FF7A5C 0 15%, transparent 16%), "
            "#F4C8FF"
        ),
        border="14px solid #1D2733",
        border_radius="42px",
        display="flex",
        align_items="center",
        justify_content="center",
        transform="rotate(-8deg)",
        box_shadow="0 24px 35px rgba(0,0,0,0.25)",
        position="relative",
        z_index="2",
    )


def keyboard() -> rx.Component:
    return rx.vstack(
        rx.grid(
            *[
                rx.box(
                    width="27px",
                    height="19px",
                    background="#E6E9EE",
                    border_radius="4px",
                )
                for _ in range(24)
            ],
            columns="8",
            spacing="2",
            margin_top="14px",
        ),
        rx.box(
            width="180px",
            height="26px",
            background="#D7DCE3",
            border_radius="5px",
            margin_top="2px",
        ),
        align="center",
        width="100%",
    )


def message_phone() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.box(
                width="46px",
                height="5px",
                background="#D1D5DB",
                border_radius="999px",
                margin="0 auto 12px auto",
            ),
            rx.hstack(
                rx.heading(
                    "New Message",
                    font_size="24px",
                    font_weight="900",
                    font_family=FONT_STACK,
                    color="#111",
                    letter_spacing="-1px",
                ),
                rx.spacer(),
                rx.box(
                    rx.text(
                        "↑",
                        color="white",
                        font_size="16px",
                        font_weight="900",
                    ),
                    width="28px",
                    height="28px",
                    background="#149CE3",
                    border_radius="50%",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                width="100%",
            ),
            rx.text("To: Breena Fain", font_size="12px", color="#149CE3"),
            rx.text(
                "Cc/Bcc, From: gabe@plainsightventures.co",
                font_size="11px",
                color="#A0A0A0",
            ),
            rx.text(
                "Subject: Outbound Conference Connect",
                font_size="11px",
                color="#A0A0A0",
            ),
            rx.box(height="1px", background="#E5E7EB", width="100%"),
            rx.text(
                "Hey Breena,",
                font_size="14px",
                color="#111",
                width="100%",
                margin_top="10px",
            ),
            rx.text(
                "Great connecting with you today at the Outbound Conference. "
                "Let’s set up a meeting: gabe.meeting",
                font_size="14px",
                color="#333",
                line_height="1.45",
                width="100%",
            ),
            rx.text(
                "Best,\nGabe Caldwell",
                font_size="14px",
                color="#111",
                white_space="pre-line",
                width="100%",
            ),
            keyboard(),
            spacing="2",
            align="start",
            width="100%",
        ),
        width=["285px", "330px"],
        height=["500px", "570px"],
        background="#F8FAFC",
        border="14px solid #1D2733",
        border_radius="42px",
        padding="26px",
        transform="rotate(8deg)",
        box_shadow="0 24px 35px rgba(0,0,0,0.25)",
        margin_left=["0px", "-35px"],
        margin_top=["-20px", "35px"],
        position="relative",
        z_index="3",
    )


def phones_section() -> rx.Component:
    return rx.flex(
        qr_phone(),
        message_phone(),
        justify="center",
        align="center",
        wrap="wrap",
        gap="0px",
        margin_top="85px",
        position="relative",
        z_index="2",
    )


def hero() -> rx.Component:
    return rx.box(
        squiggle("#FFC857", top="-70px", left="-35px", rotate="-28deg", scale="1.08"),
        squiggle("#FF7A5C", top="110px", right="-85px", rotate="8deg", scale="0.95"),
        squiggle("#00BFA6", top="420px", left="70px", rotate="-20deg", scale="0.96"),
        squiggle("#8375FF", top="590px", right="105px", rotate="-10deg", scale="0.75"),
        squiggle("#0B9BD3", bottom="-40px", left="-85px", rotate="-18deg", scale="0.92"),
        rx.vstack(
            rx.heading(
                "Don’t make\nconnecting\nawkward",
                font_size=["50px", "68px", "82px"],
                line_height="0.88",
                text_align="center",
                font_weight="900",
                font_family=FONT_STACK,
                color="#111111",
                white_space="pre-line",
                max_width="680px",
                letter_spacing="-5px",
            ),
            rx.text(
                "No more fumbling for business cards or searching for lost contacts after an event. "
                "Jive makes it easy to exchange info and keep the conversation going straight from your inbox.",
                font_size="18px",
                color="#666666",
                text_align="center",
                max_width="650px",
                line_height="1.5",
                margin_top="18px",
            ),
            rx.link(
                rx.button(
                    "Sign up free",
                    background="#111111",
                    color="white",
                    border_radius="999px",
                    padding="18px 48px",
                    font_size="17px",
                    font_weight="900",
                    font_family=FONT_STACK,
                    cursor="pointer",
                    margin_top="28px",
                    _hover={"background": "#333333"},
                ),
                href="/login",
            ),
            phones_section(),
            spacing="4",
            align="center",
            padding_top="70px",
            padding_x="20px",
            position="relative",
            z_index="2",
        ),
        position="relative",
        overflow="hidden",
        min_height="1180px",
        background="white",
    )


def step_icon(number: str, color: str) -> rx.Component:
    return rx.box(
        rx.text(
            number,
            color="white",
            font_weight="900",
            font_size="22px",
            font_family=FONT_STACK,
        ),
        width="46px",
        height="38px",
        background=color,
        border_radius="45% 55% 55% 45%",
        display="flex",
        align_items="center",
        justify_content="center",
        transform="rotate(-14deg)",
        margin_bottom="14px",
    )


def step_card(number: str, title: str, description: str, color: str) -> rx.Component:
    return rx.vstack(
        step_icon(number, color),
        rx.heading(
            title,
            font_size="21px",
            font_weight="900",
            font_family=FONT_STACK,
            color="#111",
            text_align="center",
            letter_spacing="-1px",
        ),
        rx.text(
            description,
            font_size="15px",
            color="#666",
            text_align="center",
            line_height="1.55",
            max_width="300px",
        ),
        align="center",
        spacing="2",
    )


def how_it_works() -> rx.Component:
    return rx.box(
        squiggle("#73D3E3", top="70px", right="-70px", rotate="15deg", scale="0.88"),
        squiggle("#FF7A5C", bottom="-40px", left="-90px", rotate="-25deg", scale="0.98"),
        rx.vstack(
            rx.heading(
                "Here’s how it works",
                font_size="34px",
                font_weight="900",
                font_family=FONT_STACK,
                color="#111",
                text_align="center",
                letter_spacing="-2px",
            ),
            rx.text(
                "More jiving, less shocking.",
                font_size="16px",
                color="#777",
                text_align="center",
            ),
            rx.grid(
                step_card(
                    "1",
                    "Scan the QR code",
                    "When it’s time to swap info, have your new contact scan your QR code with their phone camera.",
                    "#FFC857",
                ),
                step_card(
                    "2",
                    "Send a message",
                    "Your QR code is linked to a custom message you’ve created. All they have to do is hit Send.",
                    "#00BFA6",
                ),
                step_card(
                    "3",
                    "Follow-up from your inbox",
                    "At the end of the event, you can quickly scan your inbox and reply to everyone you met.",
                    "#8375FF",
                ),
                columns="3",
                spacing="9",
                width="100%",
                max_width="1080px",
                margin_top="58px",
            ),
            rx.link(
                rx.button(
                    "Start jiving",
                    background="#111111",
                    color="white",
                    border_radius="999px",
                    padding="18px 44px",
                    font_size="16px",
                    font_weight="900",
                    font_family=FONT_STACK,
                    cursor="pointer",
                    margin_top="48px",
                    _hover={"background": "#333333"},
                ),
                href="/login",
            ),
            spacing="3",
            align="center",
            padding_y="120px",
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
    return rx.box(
        squiggle("#00BFA6", bottom="-120px", right="-55px", rotate="-16deg", scale="1.02"),
        rx.vstack(
            jive_logo("38px"),
            rx.text(
                "Get connected and start jiving.",
                font_size="15px",
                color="#777",
                text_align="center",
            ),
            rx.hstack(
                rx.link("About", href="/login", color="#111", text_decoration="none", font_size="14px"),
                rx.link("Privacy", href="/login", color="#111", text_decoration="none", font_size="14px"),
                rx.link("Terms", href="/login", color="#111", text_decoration="none", font_size="14px"),
                rx.link("Contact", href="/login", color="#111", text_decoration="none", font_size="14px"),
                spacing="6",
                margin_top="22px",
            ),
            rx.text(
                "© 2026 Jive by Plain Sight Ventures",
                font_size="13px",
                color="#999",
                text_align="center",
                margin_top="12px",
            ),
            spacing="4",
            align="center",
            padding_y="90px",
            position="relative",
            z_index="2",
        ),
        position="relative",
        overflow="hidden",
        background="white",
    )


def login_page() -> rx.Component:
    return rx.box(
        squiggle("#73D3E3", top="-20px", left="-80px", rotate="-25deg", scale="0.75"),
        squiggle("#FFC857", top="40px", left="190px", rotate="-25deg", scale="0.90"),
        squiggle("#FF7A5C", top="30px", right="80px", rotate="10deg", scale="0.95"),
        squiggle("#00BFA6", top="300px", left="80px", rotate="10deg", scale="0.85"),
        squiggle("#0B9BD3", top="260px", right="230px", rotate="-10deg", scale="0.80"),
        squiggle("#FFC857", top="270px", right="-120px", rotate="15deg", scale="0.70"),
        squiggle("#F7BFC2", bottom="-50px", left="-120px", rotate="10deg", scale="0.70"),
        squiggle("#8375FF", bottom="-80px", left="130px", rotate="-10deg", scale="0.75"),
        squiggle("#73D3E3", bottom="-80px", right="100px", rotate="-15deg", scale="0.75"),
        rx.vstack(
            rx.link(
                jive_logo("46px"),
                href="/",
                text_decoration="none",
            ),
            rx.heading(
                "Welcome back",
                font_size="28px",
                font_weight="900",
                font_family=FONT_STACK,
                color="#111",
                margin_top="35px",
            ),
            rx.vstack(
                rx.text(
                    "Work email address",
                    font_size="15px",
                    font_weight="800",
                    color="#111",
                    width="100%",
                ),
                rx.input(
                    placeholder="Work email address",
                    type="email",
                    width="100%",
                    height="56px",
                    border="1px solid #DADDE2",
                    border_radius="8px",
                    font_size="16px",
                    padding_x="18px",
                    background="white",
                ),
                rx.button(
                    "Sign in",
                    width="100%",
                    height="56px",
                    background="#111111",
                    color="white",
                    border_radius="999px",
                    font_size="18px",
                    font_weight="900",
                    font_family=FONT_STACK,
                    cursor="pointer",
                    margin_top="16px",
                    _hover={"background": "#333333"},
                ),
                rx.button(
                    rx.hstack(
                        rx.text("G", color="#4285F4", font_weight="900", font_size="22px"),
                        rx.text("acceder con GOOGLE", color="#333", font_size="15px"),
                        justify="center",
                        align="center",
                        spacing="3",
                    ),
                    width="100%",
                    height="44px",
                    background="white",
                    color="#111",
                    border="1px solid #DADDE2",
                    border_radius="4px",
                    cursor="pointer",
                    margin_top="10px",
                ),
                rx.hstack(
                    rx.text("New here?", color="#6B7280", font_size="15px"),
                    rx.link(
                        "Sign up",
                        href="/",
                        color="#111",
                        font_weight="900",
                        text_decoration="none",
                    ),
                    justify="center",
                    width="100%",
                    margin_top="18px",
                ),
                spacing="3",
                width="100%",
                max_width="460px",
                margin_top="28px",
            ),
            rx.text(
                "©2026 Jive",
                font_size="15px",
                color="#111",
                margin_top="35px",
            ),
            align="center",
            justify="center",
            min_height="100vh",
            width="100%",
            position="relative",
            z_index="2",
            padding_x="20px",
        ),
        position="relative",
        overflow="hidden",
        min_height="100vh",
        background="white",
        font_family=FONT_STACK,
    )


def index() -> rx.Component:
    return rx.box(
        navbar(),
        hero(),
        how_it_works(),
        footer(),
        background="white",
        color="#111",
        font_family=FONT_STACK,
    )


app = rx.App()
app.add_page(index, route="/", title="Jive Landing Page")
app.add_page(login_page, route="/login", title="Jive Login")