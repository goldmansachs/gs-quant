"""
Copyright 2019 Goldman Sachs.
Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

  http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing,
software distributed under the License is distributed on an
"AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
KIND, either express or implied.  See the License for the
specific language governing permissions and limitations
under the License.
"""

from __future__ import annotations

from enum import Enum
from typing import Any

from gs_quant.common import *
from gs_quant.base import Base, EnumBase, gs_dataclass, name_field, renamed
from gs_quant.json_convertors import DateTime


class Division(EnumBase, Enum):    
    
    SECDIV = 'SECDIV'
    IBD = 'IBD'
    RISK = 'RISK'
    GIR = 'GIR'
    EO = 'EO'
    KENSHO = 'KENSHO'    


class InvestmentRecommendationDirection(EnumBase, Enum):    
    
    Buy = 'Buy'
    Hold = 'Hold'
    Sell = 'Sell'
    Strategy = 'Strategy'    


class Language(EnumBase, Enum):    
    
    """ISO 639-1 language code for the content piece"""

    an = 'an'
    ar = 'ar'
    _as = 'as'
    av = 'av'
    ay = 'ay'
    az = 'az'
    ba = 'ba'
    be = 'be'
    bg = 'bg'
    bh = 'bh'
    bi = 'bi'
    bm = 'bm'
    bn = 'bn'
    bo = 'bo'
    br = 'br'
    bs = 'bs'
    ca = 'ca'
    ce = 'ce'
    ch = 'ch'
    co = 'co'
    cr = 'cr'
    cs = 'cs'
    cu = 'cu'
    cv = 'cv'
    cy = 'cy'
    da = 'da'
    de = 'de'
    dv = 'dv'
    dz = 'dz'
    ee = 'ee'
    el = 'el'
    en = 'en'
    eo = 'eo'
    es = 'es'
    et = 'et'
    eu = 'eu'
    fa = 'fa'
    ff = 'ff'
    fi = 'fi'
    fj = 'fj'
    fo = 'fo'
    fr = 'fr'
    fy = 'fy'
    ga = 'ga'
    gd = 'gd'
    gl = 'gl'
    gn = 'gn'
    gu = 'gu'
    gv = 'gv'
    ha = 'ha'
    he = 'he'
    hi = 'hi'
    ho = 'ho'
    hr = 'hr'
    ht = 'ht'
    hu = 'hu'
    hy = 'hy'
    hz = 'hz'
    ia = 'ia'
    id = 'id'
    ie = 'ie'
    ig = 'ig'
    ii = 'ii'
    ik = 'ik'
    io = 'io'
    _is = 'is'
    it = 'it'
    iu = 'iu'
    ja = 'ja'
    jv = 'jv'
    ka = 'ka'
    kg = 'kg'
    ki = 'ki'
    kj = 'kj'
    kk = 'kk'
    kl = 'kl'
    km = 'km'
    kn = 'kn'
    ko = 'ko'
    kr = 'kr'
    ks = 'ks'
    ku = 'ku'
    kv = 'kv'
    kw = 'kw'
    ky = 'ky'
    la = 'la'
    lb = 'lb'
    lg = 'lg'
    li = 'li'
    ln = 'ln'
    lo = 'lo'
    lt = 'lt'
    lu = 'lu'
    lv = 'lv'
    mg = 'mg'
    mh = 'mh'
    mi = 'mi'
    mk = 'mk'
    ml = 'ml'
    mn = 'mn'
    mr = 'mr'
    ms = 'ms'
    mt = 'mt'
    my = 'my'
    na = 'na'
    nb = 'nb'
    nd = 'nd'
    ne = 'ne'
    ng = 'ng'
    nl = 'nl'
    nn = 'nn'
    no = 'no'
    nr = 'nr'
    nv = 'nv'
    ny = 'ny'
    oc = 'oc'
    oj = 'oj'
    om = 'om'
    _or = 'or'
    os = 'os'
    pa = 'pa'
    pi = 'pi'
    pl = 'pl'
    ps = 'ps'
    pt = 'pt'
    qu = 'qu'
    rm = 'rm'
    rn = 'rn'
    ro = 'ro'
    ru = 'ru'
    rw = 'rw'
    sa = 'sa'
    sc = 'sc'
    sd = 'sd'
    se = 'se'
    sg = 'sg'
    si = 'si'
    sk = 'sk'
    sl = 'sl'
    sm = 'sm'
    sn = 'sn'
    so = 'so'
    sq = 'sq'
    sr = 'sr'
    ss = 'ss'
    st = 'st'
    su = 'su'
    sv = 'sv'
    sw = 'sw'
    ta = 'ta'
    te = 'te'
    tg = 'tg'
    th = 'th'
    ti = 'ti'
    tk = 'tk'
    tl = 'tl'
    tn = 'tn'
    to = 'to'
    tr = 'tr'
    ts = 'ts'
    tt = 'tt'
    tw = 'tw'
    ty = 'ty'
    ug = 'ug'
    uk = 'uk'
    ur = 'ur'
    uz = 'uz'
    ve = 've'
    vi = 'vi'
    vo = 'vo'
    wa = 'wa'
    wo = 'wo'
    xh = 'xh'
    yi = 'yi'
    yo = 'yo'
    za = 'za'
    zh = 'zh'
    zu = 'zu'    


class Origin(EnumBase, Enum):    
    
    """Where the content originated from"""

    WEB = 'WEB'
    API = 'API'
    EMAIL = 'EMAIL'
    BLOG = 'BLOG'
    ARTICLE = 'ARTICLE'    


class QueryableStatus(EnumBase, Enum):    
    
    """Status/state of a content piece that can be queried by a user"""

    Draft = 'Draft'
    Published = 'Published'
    Replaced = 'Replaced'    


@gs_dataclass
class ChannelMetadata(Base):
    name: str | None = None
    channel_visibility: Any | None = None
    restricted: bool | None = None
    streaming: bool | None = None


@gs_dataclass
class Content(Base):
    body: str | None = None
    mime_type: Any | None = None
    encoding: Any | None = None
    name: str | None = name_field()


Object = dict


@gs_dataclass
class Author(Base):
    id_: str | None = renamed('id')
    name: str | None = None
    division: Division | None = None
    email: str | None = None
    title: str | None = None
    kerberos: str | None = None


@gs_dataclass
class BulkDeleteContentResponse(Base):
    status: int | None = None
    message: str | None = None
    data: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class Certification(Base):
    submission_id: str | None = None
    version: str | None = None
    submission_state: Any | None = None
    allowed_distribution: tuple[Object, ...] | None = None
    etask_process_instance_id: str | None = None
    tags: tuple[None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DeleteContentResponse(Base):
    status: int | None = None
    message: str | None = None
    data: str | None = None
    name: str | None = name_field()


@gs_dataclass
class InvestmentRecommendationAsset(Base):
    asset_id: str | None = None
    direction: InvestmentRecommendationDirection | None = None
    currency: str | None = None
    price: float | None = None
    price_target: float | None = None
    name: str | None = name_field()


@gs_dataclass
class InvestmentRecommendationCustomAsset(Base):
    asset_name: str | None = None
    direction: InvestmentRecommendationDirection | None = None
    currency: str | None = None
    price: float | None = None
    price_target: float | None = None
    name: str | None = name_field()


@gs_dataclass
class ContentResponse(Base):
    id_: str | None = renamed('id')
    version: str | None = None
    name: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_time: DateTime | None = None
    channels: tuple[str | None, ...] | None = None
    content: Content | None = None
    language: Language | None = None


@gs_dataclass
class ContentUpdateRequest(Base):
    name: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    content: Content | None = None


@gs_dataclass
class InvestmentRecommendations(Base):
    assets: tuple[InvestmentRecommendationAsset, ...] | None = None
    custom_assets: tuple[InvestmentRecommendationCustomAsset, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class BulkContentUpdateRequestItem(Base):
    id_: str | None = renamed('id')
    update: ContentUpdateRequest | None = None
    name: str | None = name_field()


@gs_dataclass
class ContentAuditFields(Base):
    id_: str | None = renamed('id')
    version: str | None = None
    name: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    created_by_id: str | None = None
    authors: tuple[Author | None, ...] | None = None
    created_time: DateTime | None = None
    last_updated_time: DateTime | None = None


@gs_dataclass
class ContentParameters(Base):
    author_ids: tuple[str, ...] | None = None
    language: Language | None = None
    status: Any | None = None
    source: Division | None = None
    tags: tuple[str, ...] | None = None
    slug: str | None = None
    attachments: tuple[Content, ...] | None = None
    certification: Certification | None = None
    certification_type: Any | None = None
    asset_ids: tuple[str, ...] | None = None
    origin: Origin | None = None
    investment_recommendations: InvestmentRecommendations | None = None
    is_flow: bool | None = None
    is_research_summary: bool | None = None
    is_restricted: bool | None = None
    post_sharing_type: Any | None = None
    channels_metadata: tuple[ChannelMetadata, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class GetManyContentsResponse(Base):
    status: int | None = None
    message: str | None = None
    data: tuple[ContentResponse | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class BulkContentUpdateResponse(Base):
    status: int | None = None
    message: str | None = None
    data: tuple[ContentAuditFields | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ContentCreateRequest(Base):
    name: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    content: Content | None = None
    parameters: ContentParameters | None = None


@gs_dataclass
class ContentCreateResponse(Base):
    status: int | None = None
    message: str | None = None
    data: ContentAuditFields | None = None
    name: str | None = name_field()


@gs_dataclass
class ContentUpdateResponse(Base):
    status: int | None = None
    message: str | None = None
    data: ContentAuditFields | None = None
    name: str | None = name_field()
